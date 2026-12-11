(async () => {
  const fs = await import('node:fs');
  const path = await import('node:path');
  const outDir = process.env.OUT_DIR || path.resolve(process.cwd(), 'raw_crawl');
  fs.mkdirSync(outDir, { recursive: true });

  const ps = await profiles();
  const cnProf = ps.find(p => (p.name || '').includes('cnproduct@gmail.com')) || ps.find(p => p.isDefault);
  const existingSpaces = await listTaskSpaces();
  const spaceName = 'gsc-customcharms-p6e';
  const hasExisting = existingSpaces.some(s => (s.name || s.id) === spaceName);
  const task = hasExisting ? await taskSpace(spaceName) : await taskSpace(spaceName, { profileId: cnProf ? cnProf.id : undefined });
  const page = task.page('p1');

  const domain = 'customcharmsoem.com';
  let activeBase = '';
  let activePrefix = '';
  let activeRes = '';

  async function probe(u, pref) {
    const enc = encodeURIComponent(pref);
    const url = `https://search.google.com/u/${u}/search-console/sitemaps?resource_id=${enc}`;
    try {
      await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 25000 });
      await page.waitForTimeout(3000);
      return await page.evaluate(() => {
        const t = document.body?.innerText || '';
        const href = window.location.href;
        const needsLogin = href.includes('accounts.google.com') || /sign in|登录/i.test(document.title);
        const hasInput = !!document.querySelector('input[aria-label*="sitemap" i], input[placeholder*="sitemap" i], input[aria-label*="站点地图"], input[placeholder*="站点地图"]');
        const noAccess = /don't have access|oops|not a verified owner|verify your ownership|无权访问|验证您的所有权/i.test(t);
        return { href, needsLogin, hasInput, noAccess, isCn: t.includes('cnproduct@gmail.com'), snippet: t.slice(0, 220) };
      });
    } catch (e) {
      return { error: e.message };
    }
  }

  // 1. Check u=0..2 for sc-domain:customcharmsoem.com or https://customcharmsoem.com/
  let cnSlot = 1;
  for (const u of [1, 0, 2]) {
    for (const pref of [`sc-domain:${domain}`, `https://${domain}/`]) {
      const st = await probe(u, pref);
      process.stdout.write(`PROBE u=${u} ${pref} => ${JSON.stringify(st)}\n`);
      if (st.isCn) cnSlot = u;
      if (st.hasInput && !st.noAccess) {
        activeBase = `https://search.google.com/u/${u}/search-console`;
        activePrefix = pref;
        activeRes = encodeURIComponent(pref);
        break;
      }
    }
    if (activePrefix) break;
  }

  // 2. If https://customcharmsoem.com/ is not yet verified under cnproduct@gmail.com (cnSlot), verify via HTML file
  if (!activePrefix) {
    const targetPref = `https://${domain}/`;
    const encTarget = encodeURIComponent(targetPref);
    const nvUrl = `https://search.google.com/u/${cnSlot}/search-console/not-verified?original_url=/search-console/sitemaps?resource_id%3D${encTarget}&original_resource_id=${encTarget}`;
    try {
      await page.goto(nvUrl, { waitUntil: 'domcontentloaded', timeout: 25000 });
      await page.waitForTimeout(3000);
      await page.evaluate(() => {
        const el = [...document.querySelectorAll('button, [role="button"], a, span, div')].find(x => /^(verify your ownership|验证您的所有权)$/i.test((x.innerText || '').trim()) && x.getBoundingClientRect().width > 0);
        if (el) el.click();
      });
      await page.waitForTimeout(3000);
      await page.evaluate(() => {
        const el = [...document.querySelectorAll('div, span, button, [role="button"]')].find(x => /^(html file|html 文件)$/i.test((x.innerText || '').trim()) && x.getBoundingClientRect().width > 0);
        if (el) el.click();
      });
      await page.waitForTimeout(2000);
      await page.evaluate(() => {
        const v = [...document.querySelectorAll('button, [role="button"]')].find(b => /^(verify|验证)$/i.test((b.innerText || '').trim()) && b.getBoundingClientRect().width > 0);
        if (v) v.click();
      });
      await page.waitForTimeout(6000);
      const post = await page.evaluate(() => document.body?.innerText || '');
      process.stdout.write(`VERIFY POST (u=${cnSlot}): ${post.slice(0, 260)}\n`);
      if (/ownership verified|go to property|已验证所有权|转到资源/i.test(post)) {
        activeBase = `https://search.google.com/u/${cnSlot}/search-console`;
        activePrefix = targetPref;
        activeRes = encTarget;
      }
    } catch (e) {
      process.stdout.write(`VERIFY ERR: ${e.message}\n`);
    }
  }

  // 3. Fallback: use already-verified www property on cnSlot
  if (!activePrefix) {
    const wwwPref = `https://www.${domain}/`;
    const st = await probe(cnSlot, wwwPref);
    process.stdout.write(`FALLBACK u=${cnSlot} www => ${JSON.stringify(st)}\n`);
    if (st.hasInput && !st.noAccess) {
      activeBase = `https://search.google.com/u/${cnSlot}/search-console`;
      activePrefix = wwwPref;
      activeRes = encodeURIComponent(wwwPref);
    }
  }

  const submitted = [];
  const inspected = [];
  let smTableText = '';

  if (activePrefix) {
    const smUrl = `${activeBase}/sitemaps?resource_id=${activeRes}`;
    try { await page.goto(smUrl, { waitUntil: 'domcontentloaded', timeout: 25000 }); } catch (_) {}
    await page.waitForTimeout(3500);

    for (const sm of ['sitemap.xml', 'sitemap-dpp.xml']) {
      try {
        const smVal = activePrefix.startsWith('sc-domain:') ? `https://${domain}/${sm}` : sm;
        await page.fill('css:input[aria-label*="sitemap" i], input[placeholder*="sitemap" i], input[aria-label*="站点地图"], input[placeholder*="站点地图"]', smVal);
        await page.waitForTimeout(600);
        await page.evaluate(() => {
          const btn = [...document.querySelectorAll('button, [role="button"]')].find(b => /^(submit|提交)$/i.test((b.innerText || '').trim()) && b.getBoundingClientRect().width > 0);
          if (btn) btn.click();
        });
        await page.waitForTimeout(4500);
        await page.evaluate(() => {
          const b = [...document.querySelectorAll('[role="button"], button')].find(el => /^(dismiss|got it|知道了|关闭)$/i.test((el.innerText || '').trim()));
          if (b) b.click();
        });
        await page.waitForTimeout(1500);
        submitted.push({ sitemap: sm, status: 'submitted' });
      } catch (e) {
        submitted.push({ sitemap: sm, status: 'error', message: e.message });
      }
    }

    try { await page.goto(smUrl, { waitUntil: 'domcontentloaded', timeout: 25000 }); } catch (_) {}
    await page.waitForTimeout(3500);
    smTableText = await page.evaluate(() => (document.body?.innerText || '').slice(0, 2500));
    await page.screenshot({ path: path.join(outDir, 'gsc_p6_sitemaps.png') });

    const basePrefix = activePrefix.startsWith('sc-domain:') ? `https://${domain}/` : activePrefix;
    const inspectTargets = [
      basePrefix,
      `${basePrefix}product-intelligence-radar`,
      `${basePrefix}oem-odm`,
      `${basePrefix}ma-dpp`,
      `${basePrefix}contact`,
    ];

    for (const targetUrl of inspectTargets) {
      try {
        await page.goto(`${activeBase}?resource_id=${activeRes}`, { waitUntil: 'domcontentloaded', timeout: 25000 });
        await page.waitForTimeout(2500);
        await page.fill('css:input[aria-label*="Inspect" i], input[aria-label*="检查"]', targetUrl);
        await page.keyboard.press('Enter');
        try {
          await page.waitForFunction(() => {
            const t = document.body?.innerText || '';
            return (t.includes('REQUEST INDEXING') || t.includes('请求编入索引') || t.includes('URL is on Google') || t.includes('网址已编入')) && !t.includes('Retrieving data') && !t.includes('正在获取数据');
          }, undefined, { timeout: 22000 });
        } catch (_) {}

        const clickRes = await page.evaluate(() => {
          const t = document.body?.innerText || '';
          if (/quota exceeded|已超出配额/i.test(t)) return 'QUOTA_EXCEEDED';
          const btns = [...document.querySelectorAll('button, [role="button"]')];
          const req = btns.find(b => /request indexing|请求编入索引/i.test(b.innerText || '') && b.getBoundingClientRect().width > 0 && !b.disabled && b.getAttribute('aria-disabled') !== 'true');
          if (req) { req.click(); return 'CLICKED'; }
          return 'NO_BUTTON';
        });

        if (clickRes === 'QUOTA_EXCEEDED') {
          inspected.push({ url: targetUrl, requested: false, quotaExceeded: true });
          break;
        }
        if (clickRes === 'CLICKED') {
          await page.waitForTimeout(18000);
          const modalTxt = await page.evaluate(() => document.body?.innerText || '');
          const quotaHit = /quota exceeded|已超出配额/i.test(modalTxt);
          const reqOk = /indexing requested|已请求编入索引/i.test(modalTxt);
          await page.evaluate(() => {
            const b = [...document.querySelectorAll('[role="button"], button')].find(el => /^(got it|dismiss|close|知道了|关闭)$/i.test((el.innerText || '').trim()));
            if (b) b.click();
          });
          inspected.push({ url: targetUrl, requested: reqOk || !quotaHit, quotaExceeded: quotaHit });
          if (quotaHit) break;
        } else {
          inspected.push({ url: targetUrl, requested: false, note: clickRes });
        }
      } catch (e) {
        inspected.push({ url: targetUrl, error: e.message });
      }
    }
  }

  const out = { domain, activePrefix, activeBase, submitted, inspected, smTableText };
  fs.writeFileSync(path.join(outDir, 'gsc_p6_results.json'), JSON.stringify(out, null, 2));
  process.stdout.write(`FINAL_GSC: ${JSON.stringify({ activePrefix, submitted, inspected })}\n`);
  await task.finish({ keep: 'all' });
})();
