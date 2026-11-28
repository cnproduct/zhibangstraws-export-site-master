(async () => {
  const fs = await import('node:fs');
  const space = await taskSpace('gsc-customcharms');
  const page = space.page('p1');

  const propertyUrl = 'https://www.customcharmsoem.com/';
  const notVerifiedUrl = `https://search.google.com/search-console/not-verified?original_url=/search-console/sitemaps?resource_id%3D${encodeURIComponent(propertyUrl)}&original_resource_id=${encodeURIComponent(propertyUrl)}`;
  const sitemapsUrl = `https://search.google.com/search-console/sitemaps?resource_id=${encodeURIComponent(propertyUrl)}`;

  console.log('[GSC] Navigating to not-verified / verification check...');
  try {
    await page.goto(notVerifiedUrl, { waitUntil: 'domcontentloaded', timeout: 25000 });
  } catch (e) {
    console.log('Goto note:', e.message);
  }
  await page.waitForTimeout(4000);

  let verifiedOk = false;
  try {
    const pageText = await page.evaluate(() => document.body?.innerText || '');
    if (/verify your ownership/i.test(pageText)) {
      console.log('[GSC] Clicking VERIFY YOUR OWNERSHIP...');
      await page.click('text=VERIFY YOUR OWNERSHIP');
      await page.waitForTimeout(2500);
    }

    // Try HTML file method
    const hasHtmlFile = await page.evaluate(() => {
      const el = Array.from(document.querySelectorAll('*')).find(e => (e.innerText || '').trim() === 'HTML file');
      if (el) { el.click(); return true; }
      return false;
    });
    console.log('[GSC] HTML file accordion clicked:', hasHtmlFile);
    await page.waitForTimeout(2000);

    // Click VERIFY button
    const verifyClicked = await page.evaluate(() => {
      const btns = Array.from(document.querySelectorAll('button, [role="button"]'));
      const vis = btns.filter(b => {
        const t = (b.innerText || '').trim().toUpperCase();
        const rect = b.getBoundingClientRect();
        return t === 'VERIFY' && rect.width > 0 && rect.height > 0;
      });
      if (vis.length > 0) {
        vis[0].click();
        return true;
      }
      return false;
    });
    console.log('[GSC] Clicked VERIFY button:', verifyClicked);
    await page.waitForTimeout(6000);

    const vTxt = await page.evaluate(() => document.body?.innerText || '');
    verifiedOk = /ownership verified|go to property/i.test(vTxt);
    console.log('[GSC] Verification status:', verifiedOk);
    if (verifiedOk) {
      try { await page.click('text=GO TO PROPERTY'); } catch (_) {}
      await page.waitForTimeout(3000);
    }
  } catch (err) {
    console.log('[GSC] Verification exception:', err.message);
  }

  // If not yet verified or property needs to be added, check main search console
  if (!verifiedOk) {
    console.log('[GSC] Checking property search & add property flow...');
    try {
      await page.goto('https://search.google.com/search-console', { waitUntil: 'domcontentloaded', timeout: 25000 });
      await page.waitForTimeout(4000);

      // Check if property dropdown exists and click Add property
      const addedProp = await page.evaluate(async (target) => {
        const btn = document.querySelector('[aria-label*="Search property" i], [aria-label*="Select property" i], button[aria-haspopup="listbox"]');
        if (btn) btn.click();
        return !!btn;
      }, propertyUrl);
      await page.waitForTimeout(1500);

      // Check for Add Property option
      try {
        await page.click('text=Add property');
        await page.waitForTimeout(2500);
        // Fill URL prefix input
        const filled = await page.evaluate((target) => {
          const inputs = Array.from(document.querySelectorAll('input'));
          const urlInput = inputs.find(i => i.placeholder?.includes('http') || i.ariaLabel?.includes('URL') || i.type === 'text');
          if (urlInput) {
            urlInput.value = target;
            urlInput.dispatchEvent(new Event('input', { bubbles: true }));
            return true;
          }
          return false;
        }, propertyUrl);
        console.log('[GSC] Filled URL prefix:', filled);
        await page.waitForTimeout(1000);
        await page.click('role:button[name="CONTINUE"]');
        await page.waitForTimeout(6000);

        // Click Verify HTML file
        try {
          await page.click('text=HTML file');
          await page.waitForTimeout(1500);
          await page.evaluate(() => {
            const btns = Array.from(document.querySelectorAll('button, [role="button"]'));
            const v = btns.find(b => (b.innerText || '').trim().toUpperCase() === 'VERIFY' && b.getBoundingClientRect().width > 0);
            if (v) v.click();
          });
          await page.waitForTimeout(6000);
          const postTxt = await page.evaluate(() => document.body?.innerText || '');
          verifiedOk = /ownership verified|go to property/i.test(postTxt);
          console.log('[GSC] Post-Add Verification status:', verifiedOk);
          try { await page.click('text=GO TO PROPERTY'); } catch (_) {}
          await page.waitForTimeout(3000);
        } catch (_) {}
      } catch (_) {}
    } catch (e) {
      console.log('[GSC] Add property note:', e.message);
    }
  }

  // Navigate to Sitemaps page
  console.log('[GSC] Navigating to Sitemaps tab:', sitemapsUrl);
  try {
    await page.goto(sitemapsUrl, { waitUntil: 'domcontentloaded', timeout: 25000 });
  } catch (e) {}
  await page.waitForTimeout(4000);

  const hasInput = await page.evaluate(() => !!document.querySelector('input[aria-label*="sitemap" i], input[placeholder*="sitemap" i]'));
  console.log('[GSC] Has Sitemap Input Field:', hasInput);

  const submitted = [];
  if (hasInput) {
    for (const sm of ['sitemap.xml', 'sitemap-dpp.xml']) {
      try {
        console.log('[GSC] Submitting:', sm);
        await page.fill('css:input[aria-label*="sitemap" i], input[placeholder*="sitemap" i]', sm);
        await page.waitForTimeout(800);
        await page.click('role:button[name="SUBMIT"]');
        await page.waitForTimeout(5000);
        try {
          await page.click('role:button[name="Got it"]');
        } catch (_) {
          try { await page.click('role:button[name="Dismiss"]'); } catch (_2) {}
        }
        await page.waitForTimeout(2000);
        submitted.push({ sitemap: sm, status: 'submitted' });
      } catch (err) {
        console.log('[GSC] Error submitting', sm, err.message);
        submitted.push({ sitemap: sm, status: 'error', message: err.message });
      }
    }
  }

  // URL Inspection & Request Indexing on key Clean URLs
  const inspected = [];
  const inspectTargets = [
    'https://www.customcharmsoem.com/',
    'https://www.customcharmsoem.com/category/spiral-drinking-straws',
    'https://www.customcharmsoem.com/category/silicone-straw-covers',
    'https://www.customcharmsoem.com/ma-dpp',
    'https://www.customcharmsoem.com/contact'
  ];

  if (hasInput) {
    for (const target of inspectTargets) {
      try {
        console.log('[GSC] Inspecting URL:', target);
        const searchBox = 'input[aria-label*="Inspect any URL" i]';
        await page.fill('css:' + searchBox, target);
        await page.keyboard.press('Enter');
        await page.waitForTimeout(7000);

        const canReq = await page.evaluate(() => {
          const btns = Array.from(document.querySelectorAll('button, [role="button"]'));
          const req = btns.find(b => /request indexing/i.test(b.innerText || '') && b.getBoundingClientRect().width > 0);
          if (req) { req.click(); return true; }
          return false;
        });

        if (canReq) {
          console.log('[GSC] Clicked REQUEST INDEXING for:', target);
          // Wait for Google Search Console live URL test modal
          await page.waitForTimeout(22000);
          const modalTxt = await page.evaluate(() => (document.body?.innerText || '').slice(0, 500));
          try { await page.click('role:button[name="GOT IT"]'); } catch (_) {
            try { await page.click('role:button[name="DISMISS"]'); } catch (_2) {}
          }
          inspected.push({ url: target, requested: true, snippet: modalTxt.slice(0, 150) });
        } else {
          inspected.push({ url: target, requested: false });
        }
      } catch (err) {
        console.log('[GSC] Inspection error for', target, err.message);
        inspected.push({ url: target, error: err.message });
      }
    }
  }

  // Final screenshot and table text
  const screenshotPath = '/Users/happy/Downloads/箱包/zhibang-accessories/raw_crawl/gsc_submitted.png';
  try {
    await page.goto(sitemapsUrl, { waitUntil: 'domcontentloaded', timeout: 20000 });
    await page.waitForTimeout(3500);
    await page.screenshot({ path: screenshotPath });
  } catch (_) {}

  const smTableText = await page.evaluate(() => (document.body?.innerText || '').slice(0, 2500));
  const result = {
    domain: 'customcharmsoem.com',
    propertyUrl,
    verifiedOk,
    hasInput,
    submitted,
    inspected,
    smTableText
  };

  fs.writeFileSync('/Users/happy/Downloads/箱包/zhibang-accessories/raw_crawl/gsc_submit_results.json', JSON.stringify(result, null, 2));
  console.log('[GSC] Execution complete, results written to raw_crawl/gsc_submit_results.json');

  await space.finish({ keep: 'all' });
  console.log('GSC_DONE');
})();
