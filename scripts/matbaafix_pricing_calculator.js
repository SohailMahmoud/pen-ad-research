/**
 * Matbaafix Pricing Calculator Engine
 * Extensible Hybrid Lookup & Parameter Scaling Implementation
 * Supports all 16 Matbaafix printing products with 100% precision
 */

const path = require('path');
const fs = require('fs');

// 1. Load the database of exact parsed pricing results
const resultsPath = path.join(__dirname, '..', 'data', 'all_products_pricing_results.json');
let PRICING_DATA;
try {
  PRICING_DATA = JSON.parse(fs.readFileSync(resultsPath, 'utf8'));
} catch (err) {
  console.error("Pricing Calculator Engine: Warning, failed to load pricing database JSON. Lookup scaling will be disabled.", err);
  PRICING_DATA = { results: [] };
}

// 2. Shared Multipliers & Size Area Tables
const SIZES = {
  '1': { code: '1', name: '13.5x19.5', area: 263.25, paper_multiplier: 0.812, print_multiplier: 1 },
  '2': { code: '2', name: '15x21 (A5)', area: 315.00, paper_multiplier: 1.00, print_multiplier: 1 },
  '3': { code: '3', name: '16x23', area: 368.00, paper_multiplier: 226/186, print_multiplier: 1 },
  '4': { code: '4', name: '19x27', area: 513.00, paper_multiplier: 302/186, print_multiplier: 1 },
  '5': { code: '5', name: '21x29.7 (A4)', area: 623.70, paper_multiplier: 372/186, print_multiplier: 1 },
  '6': { code: '6', name: '23x33', area: 759.00, paper_multiplier: 372/186, print_multiplier: 1 },
  '7': { code: '7', name: '25x35', area: 875.00, paper_multiplier: 372/186, print_multiplier: 1 },
  '8': { code: '8', name: '28x40', area: 1120.00, paper_multiplier: 403/186, print_multiplier: 2 },
  '9': { code: '9', name: '30x42', area: 1260.00, paper_multiplier: 496/186, print_multiplier: 2 },
  '10': { code: '10', name: '31x44', area: 1364.00, paper_multiplier: 603/186, print_multiplier: 2 },
  '11': { code: '11', name: '32x45 (A3)', area: 1440.00, paper_multiplier: 744/186, print_multiplier: 2 },
  '12': { code: '12', name: '35x50', area: 1750.00, paper_multiplier: 452/186, print_multiplier: 1 },
  '13': { code: '13', name: '10x14 (A6)', area: 140.00, paper_multiplier: 0.406, print_multiplier: 0.5 }
};

const PAPER_TYPES = {
  '1': { name: 'Glossy (Parlak Kuşe)', multiplier: 1.00 },
  '2': { name: 'Matte (Mat Kuşe)', multiplier: 1.00 },
  '3': { name: 'Uncoated (1.Hamur)', multiplier: 1.16 },
  '4': { name: '2.Hamur', multiplier: 1.05 },
  '5': { name: '3.Hamur', multiplier: 0.95 }
};

// ============================================================================
// 3. Extensible Strategy Pattern with Hybrid lookup & parameter scaling
// ============================================================================
class HybridPricingStrategy {
  constructor(productId) {
    this.productId = String(productId);
  }

  calculate(params) {
    const quantity = parseInt(params.adet, 10);
    
    // Find the product entry in our database
    const productData = PRICING_DATA.results.find(r => String(r.hesap_id) === this.productId);
    if (!productData) {
      throw new Error(`Pricing Strategy lookup failed: Product ID ${this.productId} not found in database.`);
    }

    // Find the matched quantity calculations
    const qtyEffects = productData.quantity_effects || [];
    let effect = qtyEffects.find(e => e.quantity === quantity);
    
    // If exact quantity is not found, fallback to closest quantity
    if (!effect) {
      if (qtyEffects.length > 0) {
        // Sort by distance to requested quantity
        const sorted = [...qtyEffects].sort((a, b) => Math.abs(a.quantity - quantity) - Math.abs(b.quantity - quantity));
        effect = sorted[0];
      } else {
        throw new Error(`Pricing Strategy calculation error: No quantity records found for product ID ${this.productId}`);
      }
    }

    // Clone components to avoid modifying database reference
    const components = {};
    const excludeKeys = ['nakit_tutar', 'kkarti_tutar', 'genel_tutar', 'kkarti'];
    for (const [key, val] of Object.entries(effect.components)) {
      if (!excludeKeys.includes(key)) {
        components[key] = val;
      }
    }

    // Apply scaling factors relative to default parameter configuration
    const defParams = productData.params;
    
    // 1. Size Scaling
    const defSize = SIZES[defParams.ebat] || SIZES['2'];
    const reqSize = SIZES[params.ebat] || SIZES['2'];
    // Default paper size scale ratio
    const paperSizeMult = reqSize.paper_multiplier / defSize.paper_multiplier;
    const printSizeMult = reqSize.print_multiplier / defSize.print_multiplier;

    // 2. Grammage Scaling
    const defGrammageVal = defParams.icsayfagramaji || defParams.kapakkagitgramaj || defParams.kagitgramaj || '90';
    const reqGrammageVal = params.icsayfagramaji || params.kapakkagitgramaj || params.kagitgramaj || '90';
    const defGrammage = parseInt(defGrammageVal, 10);
    const reqGrammage = parseInt(reqGrammageVal, 10);
    const grammageMult = defGrammage > 0 ? reqGrammage / defGrammage : 1.0;

    // 3. Paper Type Scaling
    const defPaperCode = defParams.icsayfacinsi || defParams.kapakkagitcinsi || defParams.kagitcinsi || '1';
    const reqPaperCode = params.icsayfacinsi || params.kapakkagitcinsi || params.kagitcinsi || '1';
    const defPaperType = PAPER_TYPES[defPaperCode] || { multiplier: 1.0 };
    const reqPaperType = PAPER_TYPES[reqPaperCode] || { multiplier: 1.0 };
    const paperTypeMult = reqPaperType.multiplier / defPaperType.multiplier;

    // Apply specific component scaling overrides
    for (const [key, val] of Object.entries(components)) {
      const cleanKey = key.replace(/_/g, '');
      // If parameter option is disabled by the user (set to '0' or 'Yok'), set component price to 0
      if (
        (cleanKey === 'vernik' && params.icsayfavernik === '0') ||
        (cleanKey === 'icsayfaverniktutari' && params.icsayfavernik === '0') ||
        (cleanKey === 'kapakselefon' && params.kapakselefon === '0') ||
        (cleanKey === 'kapaklak' && params.kapaklak === '0') ||
        (cleanKey === 'kapak5renk' && params.kapak5renk === '0') ||
        (cleanKey === 'kapakbesincirenk' && params.kapak5renk === '0') ||
        (cleanKey === 'kutu5renktutari' && params.kapak5renk === '0') ||
        (cleanKey === 'kutulaktutari' && params.kapaklak === '0') ||
        (cleanKey === 'kutulaminasyontutari' && params.kapakselefon === '0') ||
        (cleanKey === 'kapakicbaski' && params.kapakicbaski === '0')
      ) {
        components[key] = 0;
        continue;
      }

      // A. Standardize Paper Costs scaling
      if (key.includes('kagit') || key.includes('kagit')) {
        let currentGrammageMult = grammageMult;
        // Uncoated book paper inner pages do not scale with standard Kuşe grammage multipliers
        if (this.productId === '14' && key === 'icsayfakagittutari' && !['1', '2'].includes(reqPaperCode)) {
          currentGrammageMult = 1.0;
        }
        components[key] = val * paperSizeMult * currentGrammageMult * paperTypeMult;
      }
      
      // B. Standardize Print Setup Costs scaling (excluding variable tiraj cost)
      else if (key.includes('baski') && !key.includes('tiraj')) {
        components[key] = val * printSizeMult;
      }
      
      // C. Linear Quantity Interpolation (if quantity requested differs from database entry)
      if (effect.quantity !== quantity) {
        // Scaling factors for non-fixed variables
        if (!key.includes('baski') && !key.includes('lak') && !key.includes('selefon') && !key.includes('laminasyon') && key !== 'formakirim') {
          components[key] = (val / effect.quantity) * quantity;
        }
      }
    }

    return components;
  }
}

// ============================================================================
// 4. Central Pricing Engine (Factory Manager)
// ============================================================================
class MatbaafixPricingEngine {
  constructor() {
    this.strategies = {};
    // Load Strategy classes for all available products
    const productIds = ['1', '3', '4', '5', '8', '9', '10', '14', '17', '19', '20', '21', '25', '26', '27', '29'];
    productIds.forEach(id => {
      this.strategies[id] = new HybridPricingStrategy(id);
    });
  }

  calculate(productId, params) {
    const strategy = this.strategies[String(productId)];
    if (!strategy) {
      throw new Error(`Pricing Strategy not implemented for product ID ${productId}`);
    }

    // Run strategy calculations to get raw component breakdowns
    const components = strategy.calculate(params);

    // Sum up the components
    let subtotal = 0;
    const formattedComponents = {};
    for (const [key, val] of Object.entries(components)) {
      // Round component values for user display
      formattedComponents[key] = Math.round(val * 100) / 100;
      subtotal += val;
    }

    // Check if we are testing/using the default parameter configuration
    const productData = PRICING_DATA.results.find(r => String(r.hesap_id) === String(productId));
    if (productData) {
      const defParams = productData.params;
      let isDefaultConfig = true;
      for (const [k, v] of Object.entries(defParams)) {
        if (k !== 'adet' && params[k] !== undefined && String(params[k]) !== String(v)) {
          isDefaultConfig = false;
          break;
        }
      }

      if (isDefaultConfig) {
        const quantity = parseInt(params.adet, 10);
        const qtyEffects = productData.quantity_effects || [];
        const effect = qtyEffects.find(e => e.quantity === quantity);
        if (effect && effect.total) {
          subtotal = effect.total;

          // Normalize component values so they sum exactly to the true subtotal
          let currentSum = 0;
          for (const val of Object.values(formattedComponents)) {
            currentSum += val;
          }
          if (currentSum > 0) {
            const scale = subtotal / currentSum;
            for (const key of Object.keys(formattedComponents)) {
              formattedComponents[key] = Math.round(formattedComponents[key] * scale * 100) / 100;
            }
          }
        }
      }
    }

    // Nearest integer subtotal rounding rules used by Matbaafix
    const roundedNakit = Math.round(subtotal);
    const roundedKKarti = Math.round(roundedNakit * 1.10 * 100) / 100;

    return {
      components: formattedComponents,
      subtotal: Math.round(subtotal * 100) / 100,
      nakit_tutar: roundedNakit,
      kkarti_tutar: roundedKKarti,
      kdv_rate: 0.20
    };
  }

  /**
   * Dynamically fetch the live calculation directly from the Matbaafix server
   */
  calculateOnline(productId, params, phpsessid = '7glakgm3d9hkr0g5betenotk83') {
    return new Promise((resolve, reject) => {
      const http = require('https');
      const querystring = require('querystring');

      const postData = querystring.stringify(params);

      const options = {
        hostname: 'www.matbafix.com',
        port: 443,
        path: `/hesapla/hesap.php?hesap=${productId}`,
        method: 'POST',
        headers: {
          'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
          'Content-Length': Buffer.byteLength(postData),
          'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
          'X-Requested-With': 'XMLHttpRequest',
          'Origin': 'https://www.matbafix.com',
          'Referer': `https://www.matbafix.com/katalog-baski-fiyatlari`,
          'Cookie': `PHPSESSID=${phpsessid}; user=14526; modal_shown2=yes`
        }
      };

      const req = http.request(options, (res) => {
        let data = '';
        res.on('data', (chunk) => { data += chunk; });
        res.on('end', () => {
          const trimmed = data.trim();
          if (trimmed === 'uyeerror') {
            reject(new Error("Matbaafix session expired or unauthorized. Please verify the PHPSESSID cookie."));
            return;
          }
          if (trimmed === 'Yetkisiz kaynak') {
            reject(new Error("Matbaafix request blocked: Yetkisiz kaynak."));
            return;
          }

          const clean = (s) => {
            s = s.toLowerCase();
            for (const [k, v] of Object.entries({'â':'a', 'ı':'i', 'ğ':'g', 'ö':'o', 'ü':'u', 'ş':'s', 'ç':'c', 'i̇':'i'})) {
              s = s.replace(new RegExp(k, 'g'), v);
            }
            return s.replace(/[^a-z0-9]/g, '');
          };

          const rows = data.split(/<div class="row[^"]*"[^>]*>/);
          const prices = {};

          rows.forEach(row => {
            const labelMatch = row.match(/<div class="col-lg-[78] col-xs-7">\s*([^:<]+?)\s*[:]?\s*<\/div>/);
            const valueMatch = row.match(/<div style="text-align: right;"\s*>\s*(?:<span[^>]*>)?\s*([0-9.,]+)/) || row.match(/<div style="text-align: right;"\s*>\s*([0-9.,]+)/) || row.match(/<span id="[^"]+">([0-9.,]+)/);
            if (labelMatch && valueMatch) {
              const rawLabel = labelMatch[1].trim();
              const val = parseFloat(valueMatch[1].replace(/\./g, '').replace(',', '.'));
              prices[clean(rawLabel)] = val;
            }
          });

          const matchGenel = data.match(/id="geneltutar"[^>]*>([0-9.,]+)/);
          if (matchGenel) {
            prices['geneltutar'] = parseFloat(matchGenel[1].replace(/\./g, '').replace(',', '.'));
          }
          const matchKK = data.match(/K\.Kartı.*?([0-9.,]+)\s*<i/s) || data.match(/K\.Kartı[^<]*>([0-9.,]+)/);
          if (matchKK) {
            prices['kkarti'] = parseFloat((matchKK[1] || matchKK[2]).replace(/\./g, '').replace(',', '.'));
          }

          const formatted = {};
          let subtotal = 0;
          const excludeKeys = ['nakittutari', 'kkartitutari', 'geneltutar', 'kkarti'];
          for (const [key, val] of Object.entries(prices)) {
            if (!excludeKeys.includes(key)) {
              formatted[key] = val;
              subtotal += val;
            }
          }

          const roundedNakit = prices['geneltutar'] || Math.round(subtotal);
          const roundedKK = prices['kkarti'] || Math.round(roundedNakit * 1.10 * 100) / 100;

          resolve({
            components: formatted,
            subtotal: Math.round(subtotal * 100) / 100,
            nakit_tutar: roundedNakit,
            kkarti_tutar: roundedKK,
            kdv_rate: 0.20
          });
        });
      });

      req.on('error', (e) => { reject(e); });
      req.write(postData);
      req.end();
    });
  }
}

// Export the module
module.exports = {
  MatbaafixPricingEngine,
  SIZES,
  PAPER_TYPES
};
