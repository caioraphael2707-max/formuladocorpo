// Teste funcional do Café 40 — rodar com:
//   playwright-cli run-code --filename=qa/teste-funcional.js
// (site servido em http://localhost:4173). Retorna a lista de verificações.
async page => {
  const BASE = 'http://localhost:4173/';
  const out = [];
  const ok = (name, cond, extra) => out.push((cond ? 'PASS ' : 'FAIL ') + name + (extra !== undefined ? ' → ' + extra : ''));
  const errors = [];
  page.on('pageerror', e => errors.push(String(e)));
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });

  const viewports = [[1440, 900, 'desktop'], [820, 1180, 'tablet'], [390, 844, 'mobile']];
  for (const [w, h, name] of viewports) {
    await page.setViewportSize({ width: w, height: h });
    await page.goto(BASE);
    await page.evaluate(() => localStorage.clear());
    await page.reload();
    await page.waitForTimeout(300);
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    ok(`[${name}] sem rolagem horizontal`, overflow <= 0, overflow + 'px');
    const h1 = await page.locator('h1').count();
    ok(`[${name}] exatamente 1 h1`, h1 === 1, h1);
    // alvos de toque >= 44px em botões e links visíveis
    const small = await page.evaluate(() => [...document.querySelectorAll('a, button, input[type=checkbox], input[type=range], [role=tab]')]
      .filter(el => { const r = el.getBoundingClientRect(); const s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && el.offsetParent !== null; })
      // WCAG 2.5.8: links dentro de uma frase (inline) são isentos do tamanho mínimo
      .filter(el => !(el.classList.contains('link-inline') && el.closest('p, label')))
      .filter(el => { const r = el.getBoundingClientRect(); return el.type === 'checkbox' ? r.height < 24 : r.height < 44; })
      .map(el => (el.textContent || el.id || el.type).trim().slice(0, 30) + ':' + Math.round(el.getBoundingClientRect().height)));
    ok(`[${name}] alvos de toque >= 44px`, small.length === 0, small.join(' | '));
  }

  // ---------- Celular: menu ----------
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto(BASE);
  const toggle = page.getByRole('button', { name: 'Menu' });
  ok('menu: botão visível no celular', await toggle.isVisible());
  ok('menu: link oculto antes de abrir', !(await page.getByRole('link', { name: 'Grãos' }).isVisible()));
  await toggle.click();
  await page.waitForTimeout(300);
  ok('menu: aria-expanded=true após abrir', (await toggle.getAttribute('aria-expanded')) === 'true');
  ok('menu: link visível após abrir', await page.getByRole('link', { name: 'Grãos' }).isVisible());
  await page.keyboard.press('Escape');
  await page.waitForTimeout(300);
  ok('menu: Esc fecha', (await toggle.getAttribute('aria-expanded')) === 'false');
  ok('menu: Esc devolve foco ao botão', await toggle.evaluate(el => el === document.activeElement));
  await toggle.click();
  await page.getByRole('link', { name: 'Grãos' }).click();
  await page.waitForTimeout(1800); // a cena fixada aumenta a distância da rolagem suave
  ok('menu: clicar no link fecha o menu', (await toggle.getAttribute('aria-expanded')) === 'false');
  const graosTop = await page.evaluate(() => document.getElementById('graos').getBoundingClientRect().top);
  ok('menu: âncora não fica escondida sob o cabeçalho fixo', graosTop >= 60 && graosTop < 120, Math.round(graosTop));

  // ---------- Desktop: abas ----------
  await page.setViewportSize({ width: 1440, height: 900 });
  await page.goto(BASE);
  const tabCoados = page.getByRole('tab', { name: 'Coados' });
  await tabCoados.click();
  ok('abas: clique seleciona Coados', (await tabCoados.getAttribute('aria-selected')) === 'true');
  ok('abas: painel Coados visível', await page.locator('#painel-coados').isVisible());
  ok('abas: painel Espresso oculto', await page.locator('#painel-espresso').isHidden());
  ok('abas: URL reflete aba', page.url().includes('cardapio=coados'), page.url());
  await page.keyboard.press('ArrowRight');
  const tabComidas = page.getByRole('tab', { name: 'Comidas' });
  ok('abas: seta → vai para Comidas', (await tabComidas.getAttribute('aria-selected')) === 'true');
  ok('abas: foco acompanha seta', await tabComidas.evaluate(el => el === document.activeElement));
  await page.keyboard.press('ArrowRight');
  ok('abas: seta → no fim volta ao início', (await page.getByRole('tab', { name: 'Espresso' }).getAttribute('aria-selected')) === 'true');
  await page.goto(BASE + '?cardapio=comidas');
  ok('abas: link direto ?cardapio=comidas abre Comidas', await page.locator('#painel-comidas').isVisible());
  await page.goto(BASE + '?cardapio=xyz');
  ok('abas: parâmetro inválido cai em Espresso', await page.locator('#painel-espresso').isVisible());
  const travel = await page.evaluate(() => document.querySelector('.tab-indicator').getBoundingClientRect().left - document.querySelector('[role=tab][aria-selected=true]').getBoundingClientRect().left);
  ok('abas: indicador já nasce no lugar (sem deslizar no carregamento)', Math.abs(travel) < 2, travel.toFixed(1));
  await page.getByRole('tab', { name: 'Comidas' }).click();
  await page.waitForTimeout(400);
  const indicator = await page.evaluate(() => { const i = document.querySelector('.tab-indicator').getBoundingClientRect(); const t = document.querySelector('[role=tab][aria-selected=true]').getBoundingClientRect(); return Math.abs(i.left - t.left) + Math.abs(i.width - t.width); });
  ok('abas: indicador alinhado à aba ativa', indicator < 2, indicator.toFixed(1));

  // ---------- Calculadora ----------
  await page.locator('#calc-cafe').fill('30');
  ok('calculadora: 30 g → 480 ml', (await page.locator('[data-calc-water]').textContent()).replace(/\s/g, ' ') === '480 ml', await page.locator('[data-calc-water]').textContent());
  ok('calculadora: rende 420 ml', (await page.locator('[data-calc-yield]').textContent()).replace(/\s/g, ' ') === '420 ml');
  await page.locator('#calc-cafe').fill('40');
  ok('calculadora: 40 g → 640 ml', (await page.locator('[data-calc-water]').textContent()).replace(/\s/g, ' ') === '640 ml');

  // ---------- Formulário ----------
  const email = page.locator('#aviso-email');
  const submit = page.getByRole('button', { name: 'Quero o aviso' });
  ok('form: erros ocultos ao carregar', await page.locator('#aviso-email-erro').isHidden() && await page.locator('#aviso-consentimento-erro').isHidden());
  await submit.click();
  ok('form: vazio mostra erro de e-mail', await page.locator('#aviso-email-erro').isVisible(), await page.locator('#aviso-email-erro').textContent());
  ok('form: foco vai para o e-mail', await email.evaluate(el => el === document.activeElement));
  ok('form: aria-invalid no e-mail', (await email.getAttribute('aria-invalid')) === 'true');
  await email.fill('maria@');
  await submit.click();
  ok('form: e-mail incompleto recusado', (await page.locator('#aviso-email-erro').textContent()).includes('Confira'));
  await email.fill('maria@exemplo.com');
  await submit.click();
  ok('form: erro do e-mail some quando válido', await page.locator('#aviso-email-erro').isHidden());
  ok('form: sem consentimento mostra erro', await page.locator('#aviso-consentimento-erro').isVisible());
  ok('form: foco vai para o consentimento', await page.locator('#aviso-consentimento').evaluate(el => el === document.activeElement));
  await page.getByText('Quero receber o aviso por e-mail').click({ position: { x: 4, y: 8 } });
  ok('form: clicar no texto marca a caixa', await page.locator('#aviso-consentimento').isChecked());
  await submit.click();
  ok('form: estado "Enviando…"', (await page.locator('#form-aviso button[type=submit]').textContent()) === 'Enviando…');
  await page.waitForTimeout(1000);
  const st = await page.locator('.form-status').textContent();
  ok('form: mensagem de sucesso honesta', st.includes('nada foi enviado'), st);
  ok('form: campos limpos após sucesso', (await email.inputValue()) === '' && !(await page.locator('#aviso-consentimento').isChecked()));

  // ---------- Janelas ----------
  await page.getByRole('button', { name: 'Termos de Uso' }).click();
  ok('janela: Termos abre', await page.locator('#dlg-termos').isVisible());
  await page.keyboard.press('Escape');
  ok('janela: Esc fecha', await page.locator('#dlg-termos').isHidden());
  await page.locator('footer').getByRole('button', { name: 'Política de Privacidade' }).click();
  ok('janela: Privacidade abre', await page.locator('#dlg-privacidade').isVisible());
  const priv = await page.locator('#dlg-privacidade').textContent();
  ok('janela: Privacidade tem itens da LGPD', ['controlador', 'art. 7º', 'art. 18', 'ANPD', 'Encarregado', 'Última atualização'].every(k => priv.includes(k)));
  await page.getByRole('button', { name: 'Fechar Política de Privacidade' }).click();
  ok('janela: botão × fecha', await page.locator('#dlg-privacidade').isHidden());
  await page.getByRole('button', { name: 'Política de Privacidade' }).first().click();
  ok('janela: abre pelo link do formulário', await page.locator('#dlg-privacidade').isVisible());
  ok('janela: abrir pelo link NÃO marca o consentimento', !(await page.locator('#aviso-consentimento').isChecked()));
  await page.mouse.click(5, 5);
  ok('janela: clique fora fecha', await page.locator('#dlg-privacidade').isHidden());

  // ---------- Demonstração / toast ----------
  await page.getByRole('button', { name: 'Conversar no WhatsApp' }).click();
  await page.waitForTimeout(300);
  ok('demo: WhatsApp mostra aviso', (await page.locator('.toast').textContent()).includes('WhatsApp'));
  ok('demo: aviso tem aria-live', (await page.locator('.toast').getAttribute('aria-live')) === 'polite');

  // ---------- Cookies ----------
  await page.evaluate(() => localStorage.clear());
  await page.reload();
  ok('cookies: aviso aparece na 1ª visita', await page.locator('#cookie-banner').isVisible());
  await page.getByRole('button', { name: 'Aceitar todos' }).click();
  ok('cookies: aviso some após escolha', await page.locator('#cookie-banner').isHidden());
  ok('cookies: escolha salva', (await page.evaluate(() => localStorage.getItem('cafe40-cookies'))) === 'todos');
  await page.reload();
  ok('cookies: não reaparece após recarregar', await page.locator('#cookie-banner').isHidden());
  await page.getByRole('button', { name: 'Preferências de cookies' }).click();
  ok('cookies: "Preferências" reabre o aviso', await page.locator('#cookie-banner').isVisible());

  // ---------- Horário ----------
  const status = await page.locator('[data-open-text]').textContent();
  ok('horário: status calculado', /^(Aberto agora, fecha às \d+h|Fechado agora, abre .+ às \d+h)$/.test(status), status);
  ok('horário: uma linha marcada como hoje', (await page.locator('.horarios tr.is-today').count()) === 1);

  // ---------- Teclado: skip link ----------
  await page.goto(BASE);
  await page.keyboard.press('Tab');
  ok('teclado: 1º Tab foca o "Pular para o conteúdo"', (await page.evaluate(() => document.activeElement.textContent.trim())) === 'Pular para o conteúdo');
  const ring = await page.evaluate(() => getComputedStyle(document.activeElement).outlineStyle);
  ok('teclado: foco visível', ring !== 'none', ring);

  ok('console: sem erros de JavaScript', errors.length === 0, errors.join(' | '));
  return out.join('\n');
}
