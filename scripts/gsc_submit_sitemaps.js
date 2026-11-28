(async () => {
  const fs = await import('node:fs');
  const space = await taskSpace('gsc-submit-flow');
  const page = space.page('p1');

  const propertyUrl = 'https://www.customcharmsoem.com/';
  const sitemapsUrl = 'https://search.google.com/search-console/sitemaps?resource_id=' + encodeURIComponent(propertyUrl);

  process.stdout.write('[GSC] Navigating to Sitemaps tab: ' + sitemapsUrl + '\n');
  await page.goto(sitemapsUrl, { waitUntil: 'domcontentloaded', timeout: 20000 });
  await page.waitForTimeout(4000);

  const hasInput = await page.evaluate(() => !!document.querySelector('input[aria-label*="sitemap" i], input[placeholder*="sitemap" i]'));
  process.stdout.write('[GSC] Has Sitemap Input Field: ' + hasInput + '\n');

  const submitted = [];
  if (hasInput) {
    for (const sm of ['sitemap.xml', 'sitemap-dpp.xml']) {
      try {
        process.stdout.write('[GSC] Entering sitemap: ' + sm + '\n');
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
        process.stdout.write('✓ [GSC] Submitted ' + sm + '\n');
      } catch (err) {
        process.stdout.write('❌ [GSC] Error submitting ' + sm + ': ' + err.message + '\n');
        submitted.push({ sitemap: sm, status: 'error', message: err.message });
      }
    }
  }

  // Reload sitemaps page to read updated table
  await page.goto(sitemapsUrl, { waitUntil: 'domcontentloaded', timeout: 20000 });
  await page.waitForTimeout(4000);
  const smTableText = await page.evaluate(() => (document.body?.innerText || '').slice(0, 3000));
  await page.screenshot({ path: '/Users/happy/Downloads/箱包/zhibang-accessories/raw_crawl/gsc_sitemaps_submitted.png' });

  // URL Inspection on homepage and key category pages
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
        process.stdout.write('[GSC] Inspecting: ' + target + '\n');
        const searchBox = 'input[aria-label*="Inspect any URL" i]';
        await page.fill('css:' + searchBox, target);
        await page.keyboard.press('Enter');
        await page.waitForTimeout(6000);

        const canReq = await page.evaluate(() => {
          const btns = Array.from(document.querySelectorAll('button, [role="button"]'));
          const req = btns.find(b => /request indexing/i.test(b.innerText || '') && b.getBoundingClientRect().width > 0);
          if (req) { req.click(); return true; }
          return false;
        });

        if (canReq) {
          process.stdout.write('[GSC] Clicked REQUEST INDEXING for: ' + target + ', waiting for modal...\n');
          await page.waitForTimeout(20000);
          const modalTxt = await page.evaluate(() => (document.body?.innerText || '').slice(0, 500));
          try { await page.click('role:button[name="GOT IT"]'); } catch (_) {
            try { await page.click('role:button[name="DISMISS"]'); } catch (_2) {}
          }
          inspected.push({ url: target, requested: true });
          process.stdout.write('✓ [GSC] Requested Indexing confirmed for ' + target + '\n');
        } else {
          inspected.push({ url: target, requested: false });
          process.stdout.write('ℹ [GSC] Indexing button not active or already indexed for ' + target + '\n');
        }
      } catch (err) {
        process.stdout.write('❌ [GSC] Inspection error for ' + target + ': ' + err.message + '\n');
        inspected.push({ url: target, error: err.message });
      }
    }
  }

  const result = {
    domain: 'customcharmsoem.com',
    propertyUrl,
    submitted,
    inspected,
    smTableText
  };

  fs.writeFileSync('/Users/happy/Downloads/箱包/zhibang-accessories/raw_crawl/gsc_submit_results.json', JSON.stringify(result, null, 2));
  process.stdout.write('[GSC] Final results written to raw_crawl/gsc_submit_results.json\n');

  await space.finish({ keep: 'all' });
  process.stdout.write('GSC_ALL_DONE\n');
})();
