/* ToolNest —— 全部工具的前端逻辑（纯浏览器端，无后端） */
(function () {
  'use strict';

  // ---------------------------------------------------------------- helpers
  var $ = function (sel, root) { return (root || document).querySelector(sel); };
  var $$ = function (sel, root) {
    return Array.prototype.slice.call((root || document).querySelectorAll(sel));
  };
  var on = function (el, ev, fn) { if (el) el.addEventListener(ev, fn); };
  var num = function (el, def) {
    if (!el) return def === undefined ? 0 : def;
    var v = parseFloat(el.value);
    return isFinite(v) ? v : (def === undefined ? 0 : def);
  };
  var esc = function (s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  };
  var num2 = function (n) {
    if (!isFinite(n)) return '—';
    return n.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  };
  var num0 = function (n) {
    if (!isFinite(n)) return '—';
    return n.toLocaleString('en-US', { maximumFractionDigits: 0 });
  };
  var pct = function (n, d) {
    if (!isFinite(n)) return '—';
    return n.toFixed(d === undefined ? 1 : d) + '%';
  };
  var setText = function (sel, text) { var el = $(sel); if (el) el.textContent = text; };
  var bindLive = function (ids, fn) {
    ids.forEach(function (sel) {
      var el = $(sel);
      if (!el) return;
      on(el, 'input', fn);
      on(el, 'change', fn);
    });
  };

  var CURRENCY = { USD: '$', EUR: '€', GBP: '£', CNY: '¥', CAD: 'C$', AUD: 'A$' };
  var money = function (n, code) {
    var sym = CURRENCY[code] || '$';
    return sym + num2(n);
  };
  var fmtDate = function (v) {
    if (!v) return '—';
    var d = new Date(v + 'T00:00:00');
    if (isNaN(d.getTime())) return v;
    return d.toLocaleDateString('en-GB', { day: '2-digit', month: 'short', year: 'numeric' });
  };

  // ================================================================ invoice
  var invoice = {
    init: function () {
      var tbody = $('#inv-items tbody');
      if (!tbody) return;

      var addRow = function (desc, qty, rate) {
        var tr = document.createElement('tr');
        tr.innerHTML =
          '<td><input class="i-desc" type="text" placeholder="Description of work"></td>' +
          '<td><input class="i-qty" type="number" min="0" step="0.01"></td>' +
          '<td><input class="i-rate" type="number" min="0" step="0.01"></td>' +
          '<td><button type="button" class="rm" title="Remove">×</button></td>';
        $('.i-desc', tr).value = desc || '';
        $('.i-qty', tr).value = qty === undefined ? 1 : qty;
        $('.i-rate', tr).value = rate === undefined ? 0 : rate;
        on($('.rm', tr), 'click', function () { tr.remove(); rerender(); });
        on($('.i-desc', tr), 'input', rerender);
        on($('.i-qty', tr), 'input', rerender);
        on($('.i-rate', tr), 'input', rerender);
        tbody.appendChild(tr);
      };

      var today = new Date();
      var due = new Date(today.getTime() + 30 * 86400000);
      var iso = function (d) { return d.toISOString().slice(0, 10); };
      $('#inv-date').value = iso(today);
      $('#inv-due').value = iso(due);
      $('#inv-number').value = 'INV-' + today.getFullYear() + '-' +
        String(today.getMonth() + 1).padStart(2, '0') + '-' + String(today.getDate()).padStart(2, '0');

      addRow('Monthly retainer — product design and build', 1, 1500);
      addRow('Additional development hours', 0, 95);

      on($('#inv-add'), 'click', function () { addRow('', 1, 0); });
      on($('#inv-print'), 'click', function () { window.print(); });
      on($('#inv-reset'), 'click', function () {
        $('#inv-from').value = ''; $('#inv-email').value = '';
        $('#inv-client').value = ''; $('#inv-address').value = '';
        $('#inv-tax').value = '0'; $('#inv-discount').value = '0'; $('#inv-notes').value = '';
        tbody.innerHTML = '';
        addRow('', 1, 0);
        rerender();
      });

      bindLive(['#inv-from', '#inv-email', '#inv-client', '#inv-address', '#inv-number',
        '#inv-date', '#inv-due', '#inv-tax', '#inv-discount', '#inv-currency', '#inv-notes'], rerender);

      function rerender() {
        var code = $('#inv-currency').value;
        var rows = $$('#inv-items tbody tr');
        var subtotal = 0;
        var html = '';
        rows.forEach(function (tr) {
          var desc = $('.i-desc', tr).value.trim();
          var qty = num($('.i-qty', tr), 0);
          var rate = num($('.i-rate', tr), 0);
          var amount = qty * rate;
          subtotal += amount;
          html += '<tr><td>' + esc(desc || 'Item') + '</td><td class="num">' + num0(qty) +
            '</td><td class="num">' + num2(rate) + '</td><td class="num">' + num2(amount) + '</td></tr>';
        });
        $('#inv-p-items').innerHTML = html || '<tr><td colspan="4" class="inv-muted">No line items yet</td></tr>';

        var discount = num($('#inv-discount'), 0);
        var taxRate = num($('#inv-tax'), 0);
        var taxable = Math.max(0, subtotal - discount);
        var tax = taxable * taxRate / 100;
        var total = taxable + tax;

        setText('#inv-p-from', $('#inv-from').value || 'Your business');
        setText('#inv-p-email', $('#inv-email').value);
        setText('#inv-p-client', $('#inv-client').value || 'Client');
        setText('#inv-p-address', $('#inv-address').value);
        setText('#inv-p-number', $('#inv-number').value);
        setText('#inv-p-date', fmtDate($('#inv-date').value));
        setText('#inv-p-due', fmtDate($('#inv-due').value));
        setText('#inv-p-subtotal', money(subtotal, code));
        setText('#inv-p-discount', money(discount, code));
        setText('#inv-p-tax', money(tax, code) + (taxRate ? ' (' + taxRate + '%)' : ''));
        setText('#inv-p-total', money(total, code));
        setText('#inv-p-notes', $('#inv-notes').value);
      }
      rerender();
    }
  };

  // =================================================================== rate
  var rate = {
    init: function () {
      if (!$('#rate-form')) return;
      function calc() {
        var target = num($('#rate-target'), 0);
        var costs = num($('#rate-costs'), 0);
        var tax = num($('#rate-tax'), 0) / 100;
        var margin = num($('#rate-margin'), 0) / 100;
        var weeks = num($('#rate-weeks'), 46);
        var billableWeek = num($('#rate-billable'), 25);
        var adminWeek = num($('#rate-admin'), 15);

        var afterTax = (target + costs) / Math.max(0.01, 1 - tax);
        var revenue = afterTax / Math.max(0.01, 1 - margin);
        var billableHours = billableWeek * weeks;
        var totalHours = (billableWeek + adminWeek) * weeks;
        var hourly = billableHours ? revenue / billableHours : 0;
        var effective = totalHours ? revenue / totalHours : 0;

        setText('#rate-hourly', money(hourly));
        setText('#rate-effective', money(effective));
        setText('#rate-day', money(hourly * 8));
        setText('#rate-revenue', money(revenue));
        setText('#rate-b-target', money(target));
        setText('#rate-b-costs', money(costs));
        setText('#rate-b-tax', money(afterTax - target - costs));
        setText('#rate-b-margin', money(revenue - afterTax));
        setText('#rate-b-rev', money(revenue));
        setText('#rate-b-hours', num0(billableHours) + ' h');
        setText('#rate-b-total', num0(totalHours) + ' h');
      }
      bindLive(['#rate-target', '#rate-costs', '#rate-tax', '#rate-margin', '#rate-weeks',
        '#rate-billable', '#rate-admin'], calc);
      calc();
    }
  };

  // ================================================================= margin
  var margin = {
    init: function () {
      if (!$('#margin-form')) return;
      function calc() {
        var mode = $('#margin-mode').value;
        $('#margin-revenue-box').hidden = mode !== 'revenue';
        $('#margin-cost-box').hidden = mode !== 'cost';

        var revenue, cogs, opex, target;
        if (mode === 'revenue') {
          revenue = num($('#margin-revenue'), 0);
          cogs = num($('#margin-cogs'), 0);
          opex = num($('#margin-opex'), 0);
          target = num($('#margin-target'), 40) / 100;
        } else {
          var cost = num($('#margin-cost'), 0);
          target = num($('#margin-target'), 40) / 100;
          revenue = cost / Math.max(0.01, 1 - target);
          cogs = cost;
          opex = 0;
        }

        var gp = revenue - cogs;
        var marginPct = revenue ? (gp / revenue) * 100 : 0;
        var markupPct = cogs ? (gp / cogs) * 100 : 0;
        var net = gp - opex;
        var netPct = revenue ? (net / revenue) * 100 : 0;
        var totalCost = cogs + opex;
        var priceNeeded = totalCost / Math.max(0.01, 1 - target);

        setText('#m-margin', pct(marginPct, 2));
        setText('#m-markup', pct(markupPct, 2));
        setText('#m-net', money(net));
        setText('#m-netmargin', pct(netPct, 2));
        setText('#m-b-rev', money(revenue));
        setText('#m-b-cogs', money(cogs));
        setText('#m-b-gp', money(gp));
        setText('#m-b-opex', money(opex));
        setText('#m-b-net', money(net));
        setText('#m-b-target', money(priceNeeded) + '  (' + pct(target * 100, 0) + ' margin)');
        setText('#m-tip', mode === 'revenue'
          ? 'Margin is a percentage of the selling price; markup is a percentage of the cost. ' +
            'A 50% markup is only a 33.3% margin.'
          : 'This is the price you must charge to keep the target margin — the number most people ' +
            'get wrong when they add a markup instead.');
      }
      bindLive(['#margin-mode', '#margin-revenue', '#margin-cogs', '#margin-opex', '#margin-cost',
        '#margin-target'], calc);
      calc();
    }
  };

  // ============================================================= break-even
  var breakeven = {
    init: function () {
      if (!$('#be-form')) return;
      function calc() {
        var mode = $('#be-mode').value;
        $('#be-units-box').hidden = mode !== 'units';
        $('#be-hours-box').hidden = mode !== 'hours';

        var fixed = num($('#be-fixed'), 0);
        var price, variable, volume, contrib, unit;
        if (mode === 'units') {
          price = num($('#be-price'), 0);
          variable = num($('#be-variable'), 0);
          volume = num($('#be-units'), 0);
          contrib = price - variable;
          unit = 'units / month';
        } else {
          price = num($('#be-rate'), 0);
          variable = 0;
          volume = num($('#be-hours'), 0);
          contrib = price;
          unit = 'hours / month';
        }

        var beUnits = contrib > 0 ? fixed / contrib : 0;
        var beRevenue = beUnits * price;
        var revenue = volume * price;
        var profit = revenue - fixed - volume * variable;
        var headroom = beUnits ? ((volume - beUnits) / beUnits) * 100 : 0;
        var safety = volume ? ((volume - beUnits) / volume) * 100 : 0;
        var ratio = price ? (contrib / price) * 100 : 0;

        setText('#be-point', num0(Math.ceil(beUnits)));
        setText('#be-point-unit', unit);
        setText('#be-revenue', money(beRevenue));
        setText('#be-contrib', money(contrib) + (mode === 'units' ? ' / unit' : ' / hour'));
        setText('#be-headroom', pct(headroom, 0));
        setText('#be-b-ratio', pct(ratio, 1));
        setText('#be-b-rev', money(revenue));
        setText('#be-b-profit', money(profit));
        setText('#be-b-berev', money(beRevenue));
        setText('#be-b-safety', pct(safety, 0));
      }
      bindLive(['#be-mode', '#be-fixed', '#be-price', '#be-variable', '#be-units', '#be-rate',
        '#be-hours'], calc);
      calc();
    }
  };

  // ================================================================== offer
  var offer = {
    init: function () {
      if (!$('#offer-form')) return;
      function calc() {
        var tax = num($('#offer-tax'), 0) / 100;
        var hourly = num($('#offer-hourly'), 50);
        var commuteHours = num($('#offer-commute-h'), 0);

        function side(p) {
          var salary = num($('#' + p + '-salary'), 0);
          var bonus = num($('#' + p + '-bonus'), 0) / 100;
          var equity = num($('#' + p + '-equity'), 0);
          var match = num($('#' + p + '-match'), 0);
          var commute = num($('#' + p + '-commute'), 0);
          var col = num($('#' + p + '-col'), 100) || 100;
          var cash = salary * (1 + bonus) + equity + match - commute;
          var adjusted = cash / (col / 100);
          return { cash: cash, adjusted: adjusted, col: col };
        }
        var a = side('a');
        var b = side('b');
        var diff = a.adjusted - b.adjusted;
        var winner = Math.abs(diff) < 1 ? 'Too close to call' : (diff > 0 ? 'Offer A' : 'Offer B');
        var pctDiff = Math.abs(b.adjusted) ? (Math.abs(diff) / Math.abs(b.adjusted)) * 100 : 0;
        var commuteCost = commuteHours * 52 * hourly;

        setText('#o-a-total', money(a.cash));
        setText('#o-a-adj', money(a.adjusted) + ' adjusted (COL ' + a.col + ')');
        setText('#o-b-total', money(b.cash));
        setText('#o-b-adj', money(b.adjusted) + ' adjusted (COL ' + b.col + ')');
        setText('#o-winner', winner);
        setText('#o-difference', money(Math.abs(diff)) + ' · ' + pct(pctDiff, 1) + ' difference');
        setText('#o-net', money((diff >= 0 ? a.adjusted : b.adjusted) * (1 - tax) / 12));
        setText('#o-a-cash', money(a.cash));
        setText('#o-a-adjrow', money(a.adjusted));
        setText('#o-b-cash', money(b.cash));
        setText('#o-b-adjrow', money(b.adjusted));
        setText('#o-diff-row', money(diff));
        setText('#o-commute', money(commuteCost) + ' (at ' + money(hourly) + '/h)');
      }
      bindLive(['#a-salary', '#a-bonus', '#a-equity', '#a-match', '#a-commute', '#a-col',
        '#b-salary', '#b-bonus', '#b-equity', '#b-match', '#b-commute', '#b-col',
        '#offer-tax', '#offer-hourly', '#offer-commute-h'], calc);
      calc();
    }
  };

  // ==================================================================== sla
  var sla = {
    init: function () {
      if (!$('#sla-form')) return;
      var PERIODS = { day: 86400, week: 604800, month: 2592000, year: 31536000 };
      function calc() {
        var target = num($('#sla-target'), 99.9);
        var key = $('#sla-period').value;
        var periodSeconds = PERIODS[key] || 2592000;
        var requests = num($('#sla-requests'), 0);
        var burn = num($('#sla-burn'), 1);

        var downSeconds = periodSeconds * (1 - target / 100);
        var downMinutes = downSeconds / 60;
        var yearSeconds = 31536000 * (1 - target / 100);
        var fails = requests * (1 - target / 100);
        var incidentMinutes = downMinutes / 4;
        var consumed = Math.min(100, burn * 100);
        var exhaustSeconds = burn > 0 ? periodSeconds / burn : 0;

        setText('#sla-down', downMinutes >= 60
          ? (downMinutes / 60).toFixed(2) + ' h'
          : downMinutes.toFixed(1) + ' min');
        setText('#sla-down-unit', 'per ' + key);
        setText('#sla-fails', num0(fails));
        setText('#sla-incident', num0(incidentMinutes) + ' min');
        setText('#sla-burnout', burn.toFixed(1) + '×');
        setText('#sla-b-pct', pct((1 - target / 100) * 100, 4));
        setText('#sla-b-sec', num0(downSeconds) + ' s');
        setText('#sla-b-hours', (downSeconds / 3600).toFixed(2) + ' h');
        setText('#sla-b-days', (yearSeconds / 86400).toFixed(3) + ' days / year');
        setText('#sla-b-consumed', pct(consumed, 0));
        setText('#sla-b-exhaust', burn > 0
          ? (exhaustSeconds >= 3600 ? (exhaustSeconds / 3600).toFixed(1) + ' h'
            : (exhaustSeconds / 60).toFixed(1) + ' min')
          : '—');
      }
      bindLive(['#sla-target', '#sla-period', '#sla-requests', '#sla-burn'], calc);
      calc();
    }
  };

  // ================================================================ meeting
  var meeting = {
    init: function () {
      if (!$('#meet-form')) return;
      function calc() {
        var people = num($('#mt-people'), 1);
        var rate = num($('#mt-rate'), 0);
        var minutes = num($('#mt-minutes'), 60);
        var weekly = num($('#mt-weekly'), 1);
        var weeks = num($('#mt-weeks'), 46);
        var tax = num($('#mt-tax'), 0);
        var effMinutes = minutes + tax;

        var perMeeting = people * rate * (effMinutes / 60);
        var perWeek = perMeeting * weekly;
        var perYear = perWeek * weeks;
        var perPerson = rate * (effMinutes / 60);
        var save = people * rate * (15 / 60);

        setText('#mt-one', money(perMeeting));
        setText('#mt-week', money(perWeek));
        setText('#mt-year', money(perYear));
        setText('#mt-person', money(perPerson));
        setText('#mt-b-hours', (effMinutes / 60).toFixed(2) + ' h');
        setText('#mt-b-rate', money(people * rate) + ' / h');
        setText('#mt-b-one', money(perMeeting));
        setText('#mt-b-days', (effMinutes / 60 / 8).toFixed(2) + ' days (1 person)');
        setText('#mt-b-save', money(save) + ' per meeting');
      }
      bindLive(['#mt-people', '#mt-rate', '#mt-minutes', '#mt-weekly', '#mt-weeks', '#mt-tax'], calc);
      calc();
    }
  };

  // =============================================================== percent
  var percent = {
    init: function () {
      if (!$('#pct-form')) return;
      var modes = {
        of: {
          label: 'of the value',
          hint: 'Calculates what a percentage of a value is.',
          work: function (a, b) { return '(b ÷ 100) × a'; }
        },
        is: {
          label: 'of the value',
          hint: 'Expresses one number as a percentage of another.',
          work: function (a, b) { return 'a ÷ b × 100'; }
        },
        change: {
          label: 'change',
          hint: 'Percentage change from the old value (A) to the new value (B).',
          work: function (a, b) { return '(b − a) ÷ a × 100'; }
        },
        disc: {
          label: 'price after discount',
          hint: 'Applies a percentage discount (A) to the original price (B).',
          work: function (a, b) { return 'b × (1 − a ÷ 100)'; }
        },
        inc: {
          label: 'price after increase',
          hint: 'Applies a percentage increase (A) to the original price (B).',
          work: function (a, b) { return 'b × (1 + a ÷ 100)'; }
        }
      };
      var mode = 'of';

      function calc() {
        var a = num($('#pct-a'), 0);
        var b = num($('#pct-b'), 0);
        var result = 0, work = '', label = '';
        if (mode === 'of') {
          result = (b / 100) * a; label = 'of the value';
          work = '(' + num2(b) + ' ÷ 100) × ' + num2(a) + ' = ' + num2(result);
        } else if (mode === 'is') {
          result = b ? (a / b) * 100 : 0; label = 'of the value';
          work = num2(a) + ' ÷ ' + num2(b) + ' × 100 = ' + pct(result, 2);
        } else if (mode === 'change') {
          result = a ? ((b - a) / a) * 100 : 0; label = 'change';
          work = '(' + num2(b) + ' − ' + num2(a) + ') ÷ ' + num2(a) + ' × 100 = ' + pct(result, 2);
        } else if (mode === 'disc') {
          result = b * (1 - a / 100); label = 'price after discount';
          work = num2(b) + ' × (1 − ' + num2(a) + ' ÷ 100) = ' + num2(result);
        } else {
          result = b * (1 + a / 100); label = 'price after increase';
          work = num2(b) + ' × (1 + ' + num2(a) + ' ÷ 100) = ' + num2(result);
        }
        setText('#pct-result', mode === 'of' || mode === 'disc' || mode === 'inc'
          ? num2(result) : pct(result, 2));
        setText('#pct-result-label', label);
        setText('#pct-work', work);
        setText('#pct-dec', num2(result));
        setText('#pct-explain', modes[mode].hint);
      }

      $$('#pct-tabs .tab').forEach(function (tab) {
        on(tab, 'click', function () {
          $$('#pct-tabs .tab').forEach(function (t) { t.classList.remove('is-active'); });
          tab.classList.add('is-active');
          mode = tab.getAttribute('data-mode');
          calc();
        });
      });
      bindLive(['#pct-a', '#pct-b'], calc);
      calc();
    }
  };

  // =============================================================== timezone
  var tz = {
    init: function () {
      if (!$('#tz-form')) return;
      var ZONES = [
        ['UTC', 'UTC'], ['Europe/London', 'London'], ['Europe/Berlin', 'Berlin'],
        ['Europe/Madrid', 'Madrid'], ['Europe/Paris', 'Paris'], ['Europe/Warsaw', 'Warsaw'],
        ['Asia/Shanghai', 'Shanghai'], ['Asia/Hong_Kong', 'Hong Kong'], ['Asia/Singapore', 'Singapore'],
        ['Asia/Tokyo', 'Tokyo'], ['Asia/Seoul', 'Seoul'], ['Asia/Kolkata', 'Kolkata'],
        ['Asia/Dubai', 'Dubai'], ['Australia/Sydney', 'Sydney'], ['Australia/Perth', 'Perth'],
        ['America/New_York', 'New York'], ['America/Chicago', 'Chicago'],
        ['America/Denver', 'Denver'], ['America/Los_Angeles', 'Los Angeles'],
        ['America/Toronto', 'Toronto'], ['America/Sao_Paulo', 'São Paulo'],
        ['America/Mexico_City', 'Mexico City'], ['Africa/Johannesburg', 'Johannesburg'],
        ['Africa/Lagos', 'Lagos'], ['Africa/Cairo', 'Cairo']
      ];
      var people = [
        { name: 'You', zone: guessZone(), start: 9, end: 17 },
        { name: 'Participant 2', zone: 'UTC', start: 9, end: 17 }
      ];

      function guessZone() {
        try {
          var z = Intl.DateTimeFormat().resolvedOptions().timeZone;
          for (var i = 0; i < ZONES.length; i++) if (ZONES[i][0] === z) return z;
        } catch (e) { /* ignore */ }
        return 'UTC';
      }

      function zoneOptions(selected) {
        return ZONES.map(function (z) {
          return '<option value="' + z[0] + '"' + (z[0] === selected ? ' selected' : '') + '>' +
            z[1] + ' (' + z[0] + ')</option>';
        }).join('');
      }

      function renderPeople() {
        $('#tz-people').innerHTML = people.map(function (p, i) {
          return '<div class="form-section form-section--row" data-i="' + i + '">' +
            '<label class="field"><span class="field-label">Name</span>' +
            '<input type="text" class="tz-name" value="' + esc(p.name) + '"></label>' +
            '<label class="field"><span class="field-label">Time zone</span>' +
            '<select class="tz-zone">' + zoneOptions(p.zone) + '</select></label>' +
            '<label class="field"><span class="field-label">Start (hour)</span>' +
            '<input type="number" class="tz-start" min="0" max="24" value="' + p.start + '"></label>' +
            '<label class="field"><span class="field-label">End (hour)</span>' +
            '<input type="number" class="tz-end" min="0" max="24" value="' + p.end + '"></label>' +
            '</div>';
        }).join('');
        $$('#tz-people .form-section').forEach(function (row) {
          var i = parseInt(row.getAttribute('data-i'), 10);
          on(row.querySelector('.tz-name'), 'input', function () { people[i].name = this.value; draw(); });
          on(row.querySelector('.tz-zone'), 'change', function () { people[i].zone = this.value; draw(); });
          on(row.querySelector('.tz-start'), 'input', function () { people[i].start = num(this, 0); draw(); });
          on(row.querySelector('.tz-end'), 'input', function () { people[i].end = num(this, 0); draw(); });
        });
      }

      function parts(zone, ms) {
        var dtf = new Intl.DateTimeFormat('en-US', {
          timeZone: zone, hour12: false,
          year: 'numeric', month: '2-digit', day: '2-digit',
          hour: '2-digit', minute: '2-digit'
        });
        var out = {};
        dtf.formatToParts(new Date(ms)).forEach(function (p) { out[p.type] = p.value; });
        var hour = parseInt(out.hour, 10);
        if (hour === 24) hour = 0;
        return {
          y: parseInt(out.year, 10), m: parseInt(out.month, 10), d: parseInt(out.day, 10),
          hour: hour, minute: parseInt(out.minute, 10)
        };
      }
      function offsetMs(zone, ms) {
        var p = parts(zone, ms);
        return Date.UTC(p.y, p.m - 1, p.d, p.hour, p.minute) - ms;
      }
      function baseUtc(dateStr, zone) {
        var bits = dateStr.split('-').map(Number);
        var guess = Date.UTC(bits[0], bits[1] - 1, bits[2], 0, 0, 0);
        var base = guess - offsetMs(zone, guess);
        base = guess - offsetMs(zone, base);
        return base;
      }

      function draw() {
        var dateStr = $('#tz-date').value || new Date().toISOString().slice(0, 10);
        var base = baseUtc(dateStr, people[0].zone);
        var head = '<tr><th>' + esc(people[0].name || 'Base') + ' time</th>';
        people.forEach(function (p) {
          head += '<th>' + esc(p.name || 'Participant') + '<br><span class="inv-muted">' +
            esc(p.zone) + '</span></th>';
        });
        head += '<th>Status</th></tr>';
        $('#tz-thead').innerHTML = head;

        var body = '';
        var goodCount = 0;
        for (var h = 0; h < 24; h++) {
          var ms = base + h * 3600000;
          var cells = people.map(function (p) {
            var pt = parts(p.zone, ms);
            var ok = pt.hour >= p.start && pt.hour < p.end;
            var dayShift = (pt.d - parts(people[0].zone, ms).d);
            return { pt: pt, ok: ok, shift: dayShift };
          });
          var okCount = cells.filter(function (c) { return c.ok; }).length;
          var cls = okCount === people.length ? 'tz-row-good'
            : (okCount === 0 ? 'tz-row-bad' : 'tz-row-partial');
          if (okCount === people.length) goodCount++;
          var label = okCount === people.length ? 'good' : (okCount === 0 ? 'bad' : 'partial');
          body += '<tr class="' + cls + '"><td class="zone">' +
            String(h).padStart(2, '0') + ':00</td>';
          cells.forEach(function (c) {
            var shiftTxt = c.shift === 0 ? '' : (c.shift > 0 ? ' +' + c.shift + 'd' : ' ' + c.shift + 'd');
            body += '<td>' + String(c.pt.hour).padStart(2, '0') + ':00' +
              (shiftTxt ? '<br><span class="inv-muted">' + shiftTxt + '</span>' : '') + '</td>';
          });
          body += '<td class="tz-flag">' + label + '</td></tr>';
        }
        $('#tz-tbody').innerHTML = body;

        var chips = people.map(function (p) {
          var pt = parts(p.zone, base);
          return '<span class="tz-chip">' + esc(p.name || 'Participant') + ': ' +
            String(pt.hour).padStart(2, '0') + ':00 · ' + esc(p.zone) + '</span>';
        });
        $('#tz-summary').innerHTML = chips.join('') +
          '<span class="tz-chip">' + goodCount + ' slots work for everyone</span>';
      }

      var today = new Date().toISOString().slice(0, 10);
      $('#tz-date').value = today;
      // 顶部时区选择器与「You」这一行保持同步
      var initialZone = guessZone();
      var zoneSel = $('#tz-zone');
      for (var z = 0; z < zoneSel.options.length; z++) {
        if (zoneSel.options[z].value === initialZone) { zoneSel.value = initialZone; break; }
      }
      people[0].zone = zoneSel.value || people[0].zone;
      on(zoneSel, 'change', function () {
        people[0].zone = this.value;
        renderPeople();
        draw();
      });
      on($('#tz-date'), 'change', draw);
      on($('#tz-add'), 'click', function () {
        people.push({ name: 'Participant ' + (people.length + 1), zone: 'UTC', start: 9, end: 17 });
        renderPeople();
        draw();
      });
      renderPeople();
      draw();
    }
  };

  // ================================================================== units
  var unit = {
    init: function () {
      if (!$('#unit-form')) return;
      var CATS = {
        length: {
          base: 'm',
          units: [
            ['mm', 'Millimetre', 0.001], ['cm', 'Centimetre', 0.01], ['m', 'Metre', 1],
            ['km', 'Kilometre', 1000], ['in', 'Inch', 0.0254], ['ft', 'Foot', 0.3048],
            ['yd', 'Yard', 0.9144], ['mi', 'Mile', 1609.344]
          ]
        },
        weight: {
          base: 'kg',
          units: [
            ['mg', 'Milligram', 0.000001], ['g', 'Gram', 0.001], ['kg', 'Kilogram', 1],
            ['t', 'Tonne', 1000], ['oz', 'Ounce', 0.028349523125], ['lb', 'Pound', 0.45359237],
            ['st', 'Stone', 6.35029318]
          ]
        },
        volume: {
          base: 'l',
          units: [
            ['ml', 'Millilitre', 0.001], ['l', 'Litre', 1], ['m3', 'Cubic metre', 1000],
            ['tsp', 'Teaspoon (US)', 0.00492892159375], ['tbsp', 'Tablespoon (US)', 0.01478676478125],
            ['floz', 'Fluid ounce (US)', 0.0295735295625], ['cup', 'Cup (US)', 0.2365882365],
            ['pt', 'Pint (US)', 0.473176473], ['qt', 'Quart (US)', 0.946352946],
            ['gal', 'Gallon (US)', 3.785411784]
          ]
        },
        speed: {
          base: 'm/s',
          units: [
            ['mps', 'Metre per second', 1], ['kmh', 'Kilometre per hour', 0.2777777778],
            ['mph', 'Mile per hour', 0.44704], ['kn', 'Knot', 0.5144444444]
          ]
        },
        data: {
          base: 'B',
          units: [
            ['bit', 'Bit', 0.125], ['B', 'Byte', 1], ['KB', 'Kilobyte', 1000],
            ['MB', 'Megabyte', 1e6], ['GB', 'Gigabyte', 1e9], ['TB', 'Terabyte', 1e12],
            ['KiB', 'Kibibyte', 1024], ['MiB', 'Mebibyte', 1048576],
            ['GiB', 'Gibibyte', 1073741824]
          ]
        },
        time: {
          base: 's',
          units: [
            ['ms', 'Millisecond', 0.001], ['s', 'Second', 1], ['min', 'Minute', 60],
            ['h', 'Hour', 3600], ['day', 'Day', 86400], ['week', 'Week', 604800]
          ]
        },
        temp: {
          base: 'C',
          units: [['C', 'Celsius', 1], ['F', 'Fahrenheit', 1], ['K', 'Kelvin', 1]],
          special: true
        }
      };

      function fillSelects() {
        var cat = $('#unit-cat').value;
        var def = CATS[cat];
        var opts = def.units.map(function (u) {
          return '<option value="' + u[0] + '">' + u[1] + '</option>';
        }).join('');
        $('#unit-from').innerHTML = opts;
        $('#unit-to').innerHTML = opts;
        var first = def.units[0][0];
        var second = def.units[1] ? def.units[1][0] : first;
        if (cat === 'length') { first = 'm'; second = 'ft'; }
        if (cat === 'weight') { first = 'kg'; second = 'lb'; }
        if (cat === 'temp') { first = 'C'; second = 'F'; }
        $('#unit-from').value = first;
        $('#unit-to').value = second;
        calc();
      }

      function factor(cat, unitId) {
        var list = CATS[cat].units;
        for (var i = 0; i < list.length; i++) if (list[i][0] === unitId) return list[i][2];
        return 1;
      }
      function label(cat, unitId) {
        var list = CATS[cat].units;
        for (var i = 0; i < list.length; i++) if (list[i][0] === unitId) return list[i][1];
        return unitId;
      }
      function convert(cat, value, from, to) {
        if (cat === 'temp') {
          var c = from === 'C' ? value : from === 'F' ? (value - 32) * 5 / 9 : value - 273.15;
          if (to === 'C') return c;
          if (to === 'F') return c * 9 / 5 + 32;
          return c + 273.15;
        }
        return value * factor(cat, from) / factor(cat, to);
      }

      function calc() {
        var cat = $('#unit-cat').value;
        var v = num($('#unit-value'), 0);
        var from = $('#unit-from').value;
        var to = $('#unit-to').value;
        var result = convert(cat, v, from, to);
        var base = convert(cat, v, from, CATS[cat].base);
        setText('#unit-result', num2(result) + ' ' + label(cat, to).toLowerCase());
        setText('#unit-result-label', label(cat, to));
        setText('#unit-b-value', num2(v) + ' ' + label(cat, from).toLowerCase());
        setText('#unit-b-eq', num2(result) + ' ' + label(cat, to).toLowerCase());
        setText('#unit-b-alt', num2(base) + ' ' + CATS[cat].base);
      }

      on($('#unit-cat'), 'change', fillSelects);
      on($('#unit-from'), 'change', calc);
      on($('#unit-to'), 'change', calc);
      on($('#unit-value'), 'input', calc);
      on($('#unit-swap'), 'click', function () {
        var f = $('#unit-from').value, t = $('#unit-to').value;
        $('#unit-from').value = t; $('#unit-to').value = f;
        calc();
      });
      fillSelects();
    }
  };

  // ============================================================== payroll
  var payroll = {
    init: function () {
      var form = $('#pay-form');
      if (!form) return;
      function calc() {
        var periods = num($('#pay-frequency'), 1) || 1;
        var gross = num($('#pay-amount'), 0);
        var taxRate = num($('#pay-tax'), 0) / 100;
        var ssRate = num($('#pay-ss'), 0) / 100;
        var other = num($('#pay-other'), 0);
        var empRate = num($('#pay-employer'), 0) / 100;

        var tax = gross * taxRate;
        var ss = gross * ssRate;
        var net = gross - tax - ss - other;
        var grossYear = gross * periods;
        var netYear = net * periods;
        var empCost = grossYear * (1 + empRate);
        var eff = gross ? (net / gross) * 100 : 0;

        setText('#pay-net', num2(net));
        setText('#pay-net-year', num2(netYear));
        setText('#pay-deducted', num2(tax + ss));
        setText('#pay-employer-cost', num2(empCost));
        setText('#pay-b-gross', num2(gross));
        setText('#pay-b-tax', num2(tax));
        setText('#pay-b-ss', num2(ss));
        setText('#pay-b-other', num2(other));
        setText('#pay-b-net', num2(net));
        setText('#pay-b-eff', pct(eff, 1));
        setText('#pay-b-gross-year', num2(grossYear));
        setText('#pay-b-net-year', num2(netYear));
      }
      bindLive(['#pay-frequency', '#pay-amount', '#pay-tax', '#pay-ss', '#pay-other',
                '#pay-employer'], calc);
      calc();
    }
  };

  // =================================================================== vat
  var VAT_PRESETS = {
    '19': '19', '20': '20', '23': '23', '21': '21', '22': '22', '25': '25',
    '7.25': '7.25', '5': '5', '10': '10', '18': '18', '13': '13'
  };
  var vat = {
    init: function () {
      var form = $('#vat-form');
      if (!form) return;
      var country = $('#vat-country');
      var rate = $('#vat-rate');

      function currentRate() {
        return num(rate, 0) / 100;
      }

      function calc() {
        var amount = num($('#vat-amount'), 0);
        var mode = $('#vat-mode').value;
        var r = currentRate();
        var reverse = $('#vat-reverse').checked;

        var net, tax;
        if (mode === 'gross') {
          net = r > 0 ? amount / (1 + r) : amount;
          tax = amount - net;
        } else {
          net = amount;
          tax = net * r;
        }
        if (reverse) tax = 0;
        var gross = net + tax;
        var share = gross ? (tax / gross) * 100 : 0;

        setText('#vat-gross', num2(gross));
        setText('#vat-net', num2(net));
        setText('#vat-tax', num2(tax));
        setText('#vat-share', pct(share, 2));
        setText('#vat-b-input', num2(amount));
        setText('#vat-b-rate', reverse ? '0% (reverse charge)' : pct(r * 100, 2));
        setText('#vat-b-net', num2(net));
        setText('#vat-b-tax', num2(tax));
        setText('#vat-b-gross', num2(gross));
      }

      on(country, 'change', function () {
        var v = this.value;
        if (v !== 'custom' && VAT_PRESETS[v] !== undefined) rate.value = VAT_PRESETS[v];
        calc();
      });
      on(rate, 'input', function () {
        var v = this.value;
        if (VAT_PRESETS[v] === undefined) country.value = 'custom';
        calc();
      });
      bindLive(['#vat-amount', '#vat-mode', '#vat-reverse'], calc);
      calc();
    }
  };

  // =============================================================== overtime
  var overtime = {
    init: function () {
      var form = $('#ot-form');
      if (!form) return;
      function calc() {
        var rate = num($('#ot-rate'), 0);
        var regH = num($('#ot-regular'), 0);
        var extraH = num($('#ot-extra'), 0);
        var mult = num($('#ot-mult'), 1.5);
        var dtH = num($('#ot-double'), 0);
        var weeks = num($('#ot-weeks'), 52);

        var base = rate * regH;
        var ot = rate * mult * extraH;
        var dt = rate * 2 * dtH;
        var total = base + ot + dt;
        var hours = regH + extraH + dtH;
        var eff = hours ? total / hours : 0;
        var premium = ot + dt;
        var month = total * weeks / 12;
        var year = total * weeks;

        setText('#ot-total', num2(total));
        setText('#ot-effective', num2(eff));
        setText('#ot-premium', num2(premium));
        setText('#ot-year', num2(year));
        setText('#ot-b-base', num2(base));
        setText('#ot-b-ot', num2(ot));
        setText('#ot-b-dt', num2(dt));
        setText('#ot-b-total', num2(total));
        setText('#ot-b-hours', num2(hours) + ' h');
        setText('#ot-b-eff', num2(eff));
        setText('#ot-b-month', num2(month));
        setText('#ot-b-year', num2(year));
      }
      bindLive(['#ot-rate', '#ot-regular', '#ot-extra', '#ot-mult', '#ot-double',
                '#ot-weeks'], calc);
      calc();
    }
  };

  // ================================================================== loan
  var loan = {
    init: function () {
      var form = $('#loan-form');
      if (!form) return;

      function amortize(P, r, n, basePay, extra, freq) {
        var bal = P, i = 0, totalInterest = 0, y1Interest = 0, y1Principal = 0;
        var rows = [];
        while (bal > 0.005 && i < 1200) {
          i++;
          var interest = bal * r;
          var principal = basePay + extra - interest;
          if (principal <= 0) { principal = 0.01; }
          if (principal > bal) principal = bal;
          bal -= principal;
          totalInterest += interest;
          if (i <= freq) { y1Interest += interest; y1Principal += principal; }
          if (rows.length < 12) {
            rows.push({
              n: i,
              pay: basePay + extra,
              interest: interest,
              principal: principal,
              balance: bal
            });
          }
        }
        return {
          periods: i, totalInterest: totalInterest, rows: rows,
          y1Interest: y1Interest, y1Principal: y1Principal, paid: P + totalInterest
        };
      }

      function payoffDate(periods, freq) {
        var months = Math.round(periods / freq * 12);
        var d = new Date();
        d.setMonth(d.getMonth() + months);
        return d.toLocaleDateString('en-GB', { month: 'long', year: 'numeric' });
      }

      function calc() {
        var P = num($('#loan-principal'), 0);
        var annualRate = num($('#loan-rate'), 0);
        var years = num($('#loan-term'), 30);
        var freq = num($('#loan-freq'), 12) || 12;
        var extra = num($('#loan-extra'), 0);

        var r = annualRate / 100 / freq;
        var n = Math.max(1, Math.round(years * freq));
        var basePay = r === 0 ? P / n : P * r / (1 - Math.pow(1 + r, -n));

        var slow = amortize(P, r, n, basePay, 0, freq);
        var fast = amortize(P, r, n, basePay, extra, freq);

        var savedInterest = slow.totalInterest - fast.totalInterest;
        var monthsSaved = Math.max(0, slow.periods - fast.periods) / freq;

        setText('#loan-payment', num2(basePay + extra));
        setText('#loan-interest', num2(fast.totalInterest));
        setText('#loan-total', num2(fast.paid));
        setText('#loan-saved', num2(savedInterest));
        setText('#loan-b-pay', num2(basePay + extra));
        setText('#loan-b-n', num0(fast.periods) + ' (' + num0(fast.periods / freq) + ' years)');
        setText('#loan-b-date', payoffDate(fast.periods, freq));
        setText('#loan-b-y1', num2(fast.y1Interest));
        setText('#loan-b-y1p', num2(fast.y1Principal));
        setText('#loan-b-interest', num2(fast.totalInterest));
        setText('#loan-b-total', num2(fast.paid));
        setText('#loan-b-saved', monthsSaved > 0
          ? num2(savedInterest) + ' over ' + num2(monthsSaved) + ' years'
          : '—');

        var tbody = $('#loan-amort tbody');
        if (tbody) {
          tbody.innerHTML = fast.rows.map(function (row) {
            return '<tr><td>' + row.n + '</td><td>' + num2(row.pay) + '</td><td>' +
              num2(row.interest) + '</td><td>' + num2(row.principal) + '</td><td>' +
              num2(row.balance) + '</td></tr>';
          }).join('');
        }
      }
      bindLive(['#loan-principal', '#loan-rate', '#loan-term', '#loan-freq',
                '#loan-extra'], calc);
      calc();
    }
  };

  // =================================================================== json
  var jsonTool = {
    init: function () {
      var input = $('#json-input');
      var output = $('#json-output');
      var status = $('#json-status');
      if (!input) return;

      var SAMPLE = '{\n  "name": "ToolNest",\n  "free": true,\n  "tools": [\n' +
        '    { "slug": "invoice-generator", "category": "invoicing" },\n' +
        '    { "slug": "vat-calculator", "category": "finance" }\n  ]\n}';

      function describeError(text) {
        // V8 自带 line/column 时不再重复计算
        if (/line \d+ column \d+/.test(text)) return '';
        var pos = text.match(/position (\d+)/);
        if (pos) {
          var offset = parseInt(pos[1], 10);
          var upto = rawInput().slice(0, offset);
          var line = upto.split('\n').length;
          var col = offset - upto.lastIndexOf('\n');
          return 'Line ' + line + ', column ' + col;
        }
        return '';
      }

      function stats(data) {
        var keys = 0, arrays = 0, objects = 0, depth = 0;
        (function walk(node, level) {
          if (level > depth) depth = level;
          if (Array.isArray(node)) {
            arrays++;
            node.forEach(function (item) { walk(item, level + 1); });
          } else if (node && typeof node === 'object') {
            objects++;
            Object.keys(node).forEach(function (k) {
              keys++;
              walk(node[k], level + 1);
            });
          }
        })(data, 1);
        return { keys: keys, arrays: arrays, objects: objects, depth: depth };
      }

      // 去掉可能存在的 BOM（Windows 编辑器保存的 UTF-8 文件常带 BOM）
      function rawInput() {
        return input.value.replace(/^\uFEFF/, '');
      }

      function validate(showError) {
        var raw = rawInput();
        if (!raw.trim()) {
          status.className = 'json-status';
          status.textContent = 'Paste some JSON to get started.';
          setText('#json-valid', '—');
          setText('#json-keys', '—');
          setText('#json-depth', '—');
          setText('#json-size', num0(raw.length));
          return null;
        }
        try {
          var data = JSON.parse(raw);
          var st = stats(data);
          status.className = 'json-status is-ok';
          status.textContent = '✓ Valid JSON — ' + st.objects + ' object(s), ' +
            st.arrays + ' array(s), ' + st.keys + ' key(s).';
          setText('#json-valid', 'Yes');
          setText('#json-keys', num0(st.keys));
          setText('#json-depth', num0(st.depth));
          setText('#json-size', num0(raw.length));
          return data;
        } catch (err) {
          status.className = 'json-status is-error';
          var where = describeError(err.message);
          status.innerHTML = '✕ Invalid JSON — ' + esc(err.message) +
            (where ? ' <code>' + esc(where) + '</code>' : '');
          setText('#json-valid', 'No');
          setText('#json-keys', '—');
          setText('#json-depth', '—');
          setText('#json-size', num0(raw.length));
          if (showError) output.value = '';
          return null;
        }
      }

      function run(mode) {
        var raw = rawInput();
        if (!raw.trim()) { validate(true); return; }
        try {
          var data = JSON.parse(raw);
          if (mode === 'minify') {
            output.value = JSON.stringify(data);
          } else {
            output.value = JSON.stringify(data, null, 2);
          }
          validate(false);
        } catch (err) {
          validate(true);
        }
      }

      on($('#json-format'), 'click', function () { run('format'); });
      on($('#json-minify'), 'click', function () { run('minify'); });
      on($('#json-validate'), 'click', function () {
        var ok = validate(true);
        if (ok) output.value = JSON.stringify(ok, null, 2);
      });
      on($('#json-clear'), 'click', function () {
        input.value = ''; output.value = ''; validate(false);
      });
      on($('#json-sample'), 'click', function () {
        input.value = SAMPLE; validate(false); run('format');
      });
      on($('#json-copy'), 'click', function () {
        if (!output.value) run('format');
        if (output.value && navigator.clipboard) {
          navigator.clipboard.writeText(output.value);
        }
      });
      on(input, 'input', function () { validate(false); });
      validate(false);
    }
  };

  // ================================================================ words
  var STOPWORDS = ('a about an and any are as at be been but by can could did do does for from ' +
    'had has have he her his how i if in into is it its me my no not of on or our out she so ' +
    'some that the their them then there these they this to too up us was we were what when ' +
    'where which who will with would you your').split(' ');
  var words = {
    init: function () {
      var ta = $('#wc-text');
      if (!ta) return;
      function calc() {
        var text = ta.value;
        var trimmed = text.trim();
        var wordList = trimmed ? trimmed.split(/\s+/) : [];
        var words = wordList.length;
        var chars = text.length;
        var noSpace = text.replace(/\s/g, '').length;
        var sentences = trimmed
          ? (trimmed.match(/[^.!?…\n]+[.!?…]+/g) || [trimmed]).length
          : 0;
        var paras = trimmed ? trimmed.split(/\n\s*\n/).filter(function (p) { return p.trim(); }).length : 0;
        var lower = wordList.map(function (w) {
          return w.toLowerCase().replace(/[^a-z0-9'\-]/g, '');
        }).filter(Boolean);
        var unique = {};
        lower.forEach(function (w) { unique[w] = (unique[w] || 0) + 1; });
        var uniqueCount = Object.keys(unique).length;
        var avg = lower.length
          ? lower.reduce(function (a, b) { return a + b.length; }, 0) / lower.length
          : 0;
        var longest = lower.reduce(function (a, b) { return b.length > a.length ? b : a; }, '—');
        var readMin = words / 225;
        var speakMin = words / 130;

        setText('#wc-words', num0(words));
        setText('#wc-chars', num0(chars));
        setText('#wc-nospace', num0(noSpace));
        setText('#wc-sentences', num0(sentences));
        setText('#wc-paras', num0(paras));
        setText('#wc-unique', num0(uniqueCount));
        setText('#wc-avg', avg.toFixed(1) + ' chars');
        setText('#wc-read', readMin < 1 ? Math.ceil(readMin * 60) + ' sec'
          : (Math.round(readMin * 10) / 10) + ' min');
        setText('#wc-speak', speakMin < 1 ? Math.ceil(speakMin * 60) + ' sec'
          : (Math.round(speakMin * 10) / 10) + ' min');
        setText('#wc-longest', longest);

        var freq = Object.keys(unique)
          .filter(function (w) { return STOPWORDS.indexOf(w) === -1 && w.length > 2; })
          .map(function (w) { return { word: w, count: unique[w] }; })
          .sort(function (a, b) { return b.count - a.count || a.word.localeCompare(b.word); })
          .slice(0, 12);

        var tbody = $('#wc-keywords tbody');
        if (tbody) {
          tbody.innerHTML = freq.length
            ? freq.map(function (item) {
                var density = words ? (item.count / words * 100) : 0;
                return '<tr><td>' + esc(item.word) + '</td><td>' + item.count +
                  '</td><td>' + density.toFixed(1) + '%</td></tr>';
              }).join('')
            : '<tr class="empty"><td colspan="3">No keywords yet</td></tr>';
        }

        var firstLine = text.split('\n')[0];
        setText('#wc-title', num0(firstLine.length) + ' / 60');
        setText('#wc-meta', num0(noSpace) + ' / 155');
        setText('#wc-alt', num0(noSpace) + ' / 125');
      }
      on(ta, 'input', calc);
      calc();
    }
  };

  // =========================================================== tools search
  function initSearch() {
    var input = $('#tool-search');
    if (!input) return;
    on(input, 'input', function () {
      var q = this.value.trim().toLowerCase();
      $$('.cat-block').forEach(function (block) {
        var shown = 0;
        $$('.tool-card', block).forEach(function (card) {
          var match = !q || card.textContent.toLowerCase().indexOf(q) !== -1;
          card.style.display = match ? '' : 'none';
          if (match) shown++;
        });
        block.style.display = shown ? '' : 'none';
      });
    });
  }

  // ==================================================================== boot
  var TOOLS = {
    invoice: invoice, rate: rate, margin: margin, breakeven: breakeven,
    offer: offer, sla: sla, meeting: meeting, percent: percent, tz: tz, unit: unit,
    payroll: payroll, vat: vat, overtime: overtime, loan: loan,
    json: jsonTool, words: words
  };

  document.addEventListener('DOMContentLoaded', function () {
    var el = $('[data-tool]');
    if (el) {
      var key = el.getAttribute('data-tool');
      if (TOOLS[key]) {
        try { TOOLS[key].init(); } catch (err) {
          if (window.console) console.error('Tool ' + key + ' failed:', err);
        }
      }
    }
    initSearch();
  });
})();
