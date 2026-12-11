(async () => {
  const fs = await import('node:fs');
  const path = await import('node:path');
  const outDir = process.env.OUT_DIR || path.resolve(process.cwd(), 'raw_crawl');
  fs.mkdirSync(outDir, { recursive: true });

  const ps = await profiles();
  const cnProf = ps.find(p => (p.name || '').includes('cnproduct@gmail.com')) || ps.find(p => p.isDefault);
  const task = await taskSpace('gsc-customcharms-p6c', { profileId: cnProf ? cnProf.id : undefined });
  const page = task.page('p1');

  const domain = 'customcharmsoem.com';
  let activeBase = 'https://search.google.com/u/0/search-console';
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
        const needsLogin = href.includes('accounts.google.com') || /sign in/i.test(document.title);
        const hasInput = !!document.querySelector('input[aria-label*="sitemap" i], input[placeholder*="sitemap" i]');
        const noAccess = /don't have access|oops|not a verified owner|verify your ownership/i.test(t);
        return { href, needsLogin, hasInput, noAccess, snippet: t.slice(0, 260) };
      });
    } catch (e) {
      return { error: e.message };
    }
  }

  for (const u of [0, 1]) {
    for (const pref of [`sc-domain:${domain}`, `https://${domain}/`]) {
      const st = await probe(u, pref);
      process.stdout.write(`PROBE u=${u} ${pref} => ${JSON.stringify(st)}\n`);
      if (st.needsLogin) break;
      if (st.hasInput && !st.noAccess) {
        activeBase = `https://search.google.com/u/${u}/search-console`;
        activePrefix = pref;
        activeRes = encodeURIComponent(pref);
        break;
      }
    }
    if (activePrefix) break;
  }

  if (!activePrefix) {
    const targetPref = `https://${domain}/`;
    const encTarget = encodeURIComponent(targetPref);
    const nvUrl = `https://search.google.com/u/0/search-console/not-verified?original_url=/search-console/sitemaps?resource_id%3D${encTarget}&original_resource_id=${encTarget}`;
    try {
      await page.goto(nvUrl, { waitUntil: 'domcontentloaded', timeout: 25000 });
      await page.waitForTimeout(3000);
      try { await page.click('text=VERIFY YOUR OWNERSHIP'); await page.waitForTimeout(2500); } catch (_) {}
      try { await page.click('text=HTML file'); await page.waitForTimeout(1500); } catch (_) {}
      await page.evaluate(() => {
        const btns = [...document.querySelectorAll('button, [role="button"]')];
        const v = btns.find(b => (b.innerText || '').trim().toUpperCase() === 'VERIFY' && b.getBoundingClientRect().width > 0);
        if (v) v.click();
      });
      await page.waitForTimeout(6000);
      const post = await page.evaluate(() => document.body?.innerText || '');
      process.stdout.write(`VERIFY POST: ${post.slice(0, 240)}\n`);
      if (/ownership verified|go to property/i.test(post)) {
        activeBase = 'https://search.google.com/u/0/search-console';
        activePrefix = targetPref;
        activeRes = encTarget;
      }
    } catch (e) {
      process.stdout.write(`VERIFY ERR: ${e.message}\n`);
    }
  }

  if (!activePrefix) {
    for (const u of [0, 1, 2, 3]) {
      const st = await probe(u, `https://www.${domain}/`);
      process.stdout.write(`FALLBACK u=${u} www => ${JSON.stringify(st)}\n`);
      if (st.hasInput && !st.noAccess) {
        activeBase = `https://search.google.com/u/${u}/search-console`;
        activePrefix = `https://www.${domain}/`;
        activeRes = encodeURIComponent(activePrefix);
        break;
      }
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
        await page.fill('css:input[aria-label*="sitemap" i], input[placeholder*="sitemap" i]', sm);
        await page.waitForTimeout(600);
        await page.click('role:button[name="SUBMIT"]');
        await page.waitForTimeout(4500);
        await page.evaluate(() => {
          const b = [...document.querySelectorAll('[role="button"], button')].find(el => /^(dismiss|got it)$/i.test((el.innerText || '').trim()));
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
    smTableText = await page.evaluate(() => (document.body?.innerText || '').slice(0, 2200));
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
        await page.waitForTimeout(2000);
        await page.fill('css:input[aria-label*="Inspect any URL" i]', targetUrl);
        await page.keyboard.press('Enter');
        try {
          await page.waitForFunction(() => {
            const t = document.body?.innerText || '';
            return (t.includes('REQUEST INDEXING') || t.includes('URL is on Google') || t.includes('URL is not on Google')) && !t.includes('Retrieving data');
          }, undefined, { timeout: 22000 });
        } catch (_) {}

        const clickRes = await page.evaluate(() => {
          const t = document.body?.innerText || '';
          if (/quota exceeded/i.test(t)) return 'QUOTA_EXCEEDED';
          const btns = [...document.querySelectorAll('button, [role="button"]')];
          const req = btns.find(b => /request indexing/i.test(b.innerText || '') && b.getBoundingClientRect().width > 0 && !b.disabled && b.getAttribute('aria-disabled') !== 'true');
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
          const quotaHit = /quota exceeded/i.test(modalTxt);
          const reqOk = /indexing requested/i.test(modalTxt);
          await page.evaluate(() => {
            const b = [...document.querySelectorAll('[role="button"], button')].find(el => /^(got it|dismiss|close)$/i.test((el.innerText || '').trim()));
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
