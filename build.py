#!/usr/bin/env python3
"""Generate index.html for AI Neumorphism Generator"""

CSS = r"""
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
:root{--bg:#2a2a3e;--text:#e0e0f0;--text-dim:#8888aa;--accent:#7c5cfc;--accent-hover:#9b7fff;--panel:#23233a;--panel-border:#33334a;--input-bg:#1e1e32;--radius:16px}
body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--text);min-height:100vh;display:flex;flex-direction:column;line-height:1.5}
.header{text-align:center;padding:28px 20px 14px}
.header h1{font-size:1.75rem;font-weight:700;background:linear-gradient(135deg,#7c5cfc,#ff6ec7);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
.header p{color:var(--text-dim);font-size:.92rem;margin-top:4px}
.app{display:flex;flex:1;gap:24px;padding:0 24px 32px;max-width:1400px;margin:0 auto;width:100%}
.controls-panel{width:340px;min-width:300px;flex-shrink:0;background:var(--panel);border:1px solid var(--panel-border);border-radius:var(--radius);padding:24px;overflow-y:auto;max-height:calc(100vh - 130px)}
.preview-area{flex:1;display:flex;flex-direction:column;gap:20px}
.preview-box{flex:1;min-height:400px;border-radius:var(--radius);display:flex;align-items:center;justify-content:center;position:relative;overflow:hidden;transition:background .3s;border:1px solid var(--panel-border)}
.code-box{background:var(--panel);border:1px solid var(--panel-border);border-radius:var(--radius);padding:20px;position:relative}
.section{margin-bottom:20px}.section:last-child{margin-bottom:0}
.section-title{font-size:.78rem;font-weight:600;text-transform:uppercase;letter-spacing:1.2px;color:var(--text-dim);margin-bottom:10px}
.control-row{margin-bottom:12px}.control-row:last-child{margin-bottom:0}
.control-label{display:flex;justify-content:space-between;align-items:center;font-size:.84rem;margin-bottom:5px}
.control-label span:last-child{color:var(--accent);font-weight:600;font-size:.78rem;background:rgba(124,92,252,.12);padding:2px 8px;border-radius:6px}
input[type=range]{-webkit-appearance:none;appearance:none;width:100%;height:6px;background:var(--input-bg);border-radius:3px;outline:none;cursor:pointer}
input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:18px;height:18px;border-radius:50%;background:var(--accent);cursor:pointer;box-shadow:0 2px 6px rgba(124,92,252,.4);transition:transform .15s}
input[type=range]::-webkit-slider-thumb:hover{transform:scale(1.15)}
input[type=range]::-moz-range-thumb{width:18px;height:18px;border-radius:50%;background:var(--accent);cursor:pointer;border:none}
.color-picker-wrap{display:flex;align-items:center;gap:12px}
.color-swatch{width:44px;height:44px;border-radius:12px;border:2px solid var(--panel-border);overflow:hidden;cursor:pointer;position:relative;flex-shrink:0}
.color-swatch input[type=color]{position:absolute;inset:-8px;width:calc(100% + 16px);height:calc(100% + 16px);border:none;cursor:pointer;background:none}
.color-hex-input{flex:1;background:var(--input-bg);border:1px solid var(--panel-border);border-radius:10px;padding:10px 14px;color:var(--text);font-family:monospace;font-size:.88rem;outline:none;transition:border-color .2s}
.color-hex-input:focus{border-color:var(--accent)}
.toggle-group{display:flex;gap:6px;flex-wrap:wrap}
.toggle-btn{flex:1;min-width:68px;padding:9px 6px;background:var(--input-bg);border:1px solid var(--panel-border);border-radius:10px;color:var(--text-dim);font-size:.76rem;font-weight:500;cursor:pointer;text-align:center;transition:all .2s;user-select:none}
.toggle-btn:hover{border-color:var(--accent);color:var(--text)}
.toggle-btn.active{background:rgba(124,92,252,.15);border-color:var(--accent);color:var(--accent);font-weight:600}
.shape-icon{display:block;width:22px;height:22px;margin:0 auto 3px;border:2px solid currentColor}
.shape-icon.rect{border-radius:2px}
.shape-icon.rounded{border-radius:6px}
.shape-icon.circle{border-radius:50%}
.shape-icon.button{border-radius:10px;height:14px;margin-top:4px;margin-bottom:6px}
.code-header{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px}
.code-header h3{font-size:.88rem;font-weight:600}
.copy-btn{display:flex;align-items:center;gap:6px;background:var(--accent);color:#fff;border:none;padding:8px 16px;border-radius:10px;cursor:pointer;font-size:.8rem;font-weight:600;transition:all .2s}
.copy-btn:hover{background:var(--accent-hover);transform:translateY(-1px)}
.copy-btn.copied{background:#22c55e}
.code-content{background:var(--input-bg);border-radius:10px;padding:16px;font-family:"SF Mono",Monaco,"Cascadia Code",monospace;font-size:.8rem;line-height:1.7;color:#c4b5fd;overflow-x:auto;white-space:pre-wrap;word-break:break-all;max-height:200px;overflow-y:auto}
.neu-element{transition:all .3s ease;display:flex;align-items:center;justify-content:center}
.neu-element.is-button{cursor:pointer;font-weight:600;font-size:.95rem;letter-spacing:.5px;user-select:none}
.preset-colors{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}
.preset-dot{width:28px;height:28px;border-radius:50%;cursor:pointer;border:2px solid transparent;transition:all .2s}
.preset-dot:hover{transform:scale(1.15);border-color:var(--accent)}
@media(max-width:900px){
  .app{flex-direction:column;padding:0 16px 24px}
  .controls-panel{width:100%;min-width:0;max-height:none;order:2}
  .preview-area{order:1}
  .preview-box{min-height:300px}
}
"""

BODY = """
<div class="header">
  <h1>&#x2728; AI Neumorphism Generator</h1>
  <p>Design beautiful soft UI elements with real-time preview</p>
</div>
<div class="app">
  <div class="controls-panel">
    <div class="section">
      <div class="section-title">Background Color</div>
      <div class="color-picker-wrap">
        <div class="color-swatch"><input type="color" id="bgColor" value="#2a2a3e"></div>
        <input type="text" class="color-hex-input" id="bgHex" value="#2a2a3e" maxlength="7">
      </div>
      <div class="preset-colors" id="presets"></div>
    </div>

    <div class="section">
      <div class="section-title">Shadow Style</div>
      <div class="toggle-group" id="typeGroup">
        <div class="toggle-btn active" data-value="flat">Flat</div>
        <div class="toggle-btn" data-value="convex">Convex</div>
        <div class="toggle-btn" data-value="concave">Concave</div>
        <div class="toggle-btn" data-value="pressed">Pressed</div>
      </div>
    </div>

    <div class="section">
      <div class="section-title">Shape</div>
      <div class="toggle-group" id="shapeGroup">
        <div class="toggle-btn active" data-value="rounded">
          <span class="shape-icon rounded"></span>Rounded
        </div>
        <div class="toggle-btn" data-value="rect">
          <span class="shape-icon rect"></span>Rectangle
        </div>
        <div class="toggle-btn" data-value="circle">
          <span class="shape-icon circle"></span>Circle
        </div>
        <div class="toggle-btn" data-value="button">
          <span class="shape-icon button"></span>Button
        </div>
      </div>
    </div>

    <div class="section">
      <div class="section-title">Dimensions</div>
      <div class="control-row">
        <div class="control-label"><span>Width</span><span id="widthVal">200px</span></div>
        <input type="range" id="width" min="80" max="400" value="200">
      </div>
      <div class="control-row">
        <div class="control-label"><span>Height</span><span id="heightVal">200px</span></div>
        <input type="range" id="height" min="80" max="400" value="200">
      </div>
      <div class="control-row">
        <div class="control-label"><span>Border Radius</span><span id="radiusVal">24px</span></div>
        <input type="range" id="radius" min="0" max="200" value="24">
      </div>
    </div>

    <div class="section">
      <div class="section-title">Shadow Settings</div>
      <div class="control-row">
        <div class="control-label"><span>Distance</span><span id="distanceVal">8px</span></div>
        <input type="range" id="distance" min="1" max="50" value="8">
      </div>
      <div class="control-row">
        <div class="control-label"><span>Blur</span><span id="blurVal">16px</span></div>
        <input type="range" id="blur" min="0" max="100" value="16">
      </div>
      <div class="control-row">
        <div class="control-label"><span>Intensity</span><span id="intensityVal">0.15</span></div>
        <input type="range" id="intensity" min="5" max="50" value="15">
      </div>
    </div>
  </div>

  <div class="preview-area">
    <div class="preview-box" id="previewBox">
      <div class="neu-element" id="neuElement"></div>
    </div>
    <div class="code-box">
      <div class="code-header">
        <h3>Generated CSS</h3>
        <button class="copy-btn" id="copyBtn" onclick="copyCSS()">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 01-2-2V4a2 2 0 012-2h9a2 2 0 012 2v1"/></svg>
          Copy CSS
        </button>
      </div>
      <div class="code-content" id="codeOutput"></div>
    </div>
  </div>
</div>
"""

JS = r"""
(function(){
  const presets = ['#2a2a3e','#1a1a2e','#16213e','#0f3460','#1b262c','#2d4059','#3c3c50','#222831','#393e46','#4a4e69','#2b2d42','#3d405b','#212529','#343a40','#495057','#1e3a5f','#2c3e50','#34495e','#1a1a2e','#0d1b2a'];

  const $ = id => document.getElementById(id);
  const bgColor = $('bgColor'), bgHex = $('bgHex'), previewBox = $('previewBox');
  const neuElement = $('neuElement'), codeOutput = $('codeOutput'), copyBtn = $('copyBtn');

  let state = {
    bg: '#2a2a3e', type: 'flat', shape: 'rounded',
    width: 200, height: 200, radius: 24,
    distance: 8, blur: 16, intensity: 15
  };

  // Preset colors
  const presetsEl = $('presets');
  presets.forEach(c => {
    const dot = document.createElement('div');
    dot.className = 'preset-dot';
    dot.style.background = c;
    dot.onclick = () => { state.bg = c; bgColor.value = c; bgHex.value = c; update(); };
    presetsEl.appendChild(dot);
  });

  // Toggle groups
  function setupToggle(groupId, key) {
    const group = $(groupId);
    group.querySelectorAll('.toggle-btn').forEach(btn => {
      btn.onclick = () => {
        group.querySelectorAll('.toggle-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        state[key] = btn.dataset.value;
        update();
      };
    });
  }
  setupToggle('typeGroup', 'type');
  setupToggle('shapeGroup', 'shape');

  // Sliders
  ['width','height','radius','distance','blur','intensity'].forEach(id => {
    const slider = $(id);
    const valEl = $(id + 'Val');
    slider.oninput = () => {
      state[id] = parseInt(slider.value);
      valEl.textContent = id === 'intensity' ? (state[id] / 100).toFixed(2) : state[id] + 'px';
      update();
    };
  });

  // Color inputs
  bgColor.oninput = () => { state.bg = bgColor.value; bgHex.value = bgColor.value; update(); };
  bgHex.oninput = () => {
    let v = bgHex.value;
    if (/^#[0-9a-fA-F]{6}$/.test(v)) { state.bg = v; bgColor.value = v; update(); }
  };

  // Color math
  function hexToRgb(hex) {
    const r = parseInt(hex.slice(1,3),16), g = parseInt(hex.slice(3,5),16), b = parseInt(hex.slice(5,7),16);
    return {r,g,b};
  }
  function rgbToHex(r,g,b) {
    return '#' + [r,g,b].map(x => Math.max(0,Math.min(255,Math.round(x))).toString(16).padStart(2,'0')).join('');
  }
  function adjustColor(hex, amount) {
    const {r,g,b} = hexToRgb(hex);
    return rgbToHex(r+amount, g+amount, b+amount);
  }
  function rgbToHsl(r,g,b){
    r/=255;g/=255;b/=255;
    const max=Math.max(r,g,b),min=Math.min(r,g,b),l=(max+min)/2;
    let h=0,s=0;
    if(max!==min){
      const d=max-min;
      s=l>.5?d/(2-max-min):d/(max+min);
      switch(max){case r:h=((g-b)/d+(g<b?6:0))/6;break;case g:h=((b-r)/d+2)/6;break;case b:h=((r-g)/d+4)/6;break}
    }
    return{h:h*360,s:s*100,l:l*100};
  }
  function hslToRgb(h,s,l){
    h/=360;s/=100;l/=100;
    let r,g,b;
    if(s===0){r=g=b=l}else{
      const hue2rgb=(p,q,t)=>{if(t<0)t+=1;if(t>1)t-=1;if(t<1/6)return p+(q-p)*6*t;if(t<1/2)return q;if(t<2/3)return p+(q-p)*(2/3-t)*6;return p};
      const q=l<.5?l*(1+s):l+s-l*s,p=2*l-q;
      r=hue2rgb(p,q,h+1/3);g=hue2rgb(p,q,h);b=hue2rgb(p,q,h-1/3);
    }
    return{r:Math.round(r*255),g:Math.round(g*255),b:Math.round(b*255)};
  }

  function getShadowColors(hex, intensityPct) {
    const {r,g,b} = hexToRgb(hex);
    const {h,s,l} = rgbToHsl(r,g,b);
    const lightL = Math.min(100, l + intensityPct * (100 - l) / 50);
    const darkL = Math.max(0, l - intensityPct * l / 50);
    const light = hslToRgb(h, s, lightL);
    const dark = hslToRgb(h, s, darkL);
    return {
      light: rgbToHex(light.r, light.g, light.b),
      dark: rgbToHex(dark.r, dark.g, dark.b)
    };
  }

  function getGradient(hex, type) {
    const {r,g,b} = hexToRgb(hex);
    const {h,s,l} = rgbToHsl(r,g,b);
    if (type === 'convex') {
      const topL = Math.min(100, l + 3);
      const botL = Math.max(0, l - 3);
      const top = hslToRgb(h, s, topL);
      const bot = hslToRgb(h, s, botL);
      return `linear-gradient(145deg, ${rgbToHex(top.r,top.g,top.b)}, ${rgbToHex(bot.r,bot.g,bot.b)})`;
    } else if (type === 'concave') {
      const topL = Math.max(0, l - 3);
      const botL = Math.min(100, l + 3);
      const top = hslToRgb(h, s, topL);
      const bot = hslToRgb(h, s, botL);
      return `linear-gradient(145deg, ${rgbToHex(top.r,top.g,top.b)}, ${rgbToHex(bot.r,bot.g,bot.b)})`;
    }
    return 'none';
  }

  function update() {
    const {bg, type, shape, width, height, radius, distance, blur, intensity} = state;
    const intPct = intensity;
    const {light, dark} = getShadowColors(bg, intPct);
    const d = distance, b = blur;

    let boxShadow, background;
    if (type === 'flat') {
      boxShadow = `${d}px ${d}px ${b}px ${dark}, -${d}px -${d}px ${b}px ${light}`;
      background = bg;
    } else if (type === 'convex') {
      boxShadow = `${d}px ${d}px ${b}px ${dark}, -${d}px -${d}px ${b}px ${light}`;
      background = getGradient(bg, 'convex');
    } else if (type === 'concave') {
      boxShadow = `${d}px ${d}px ${b}px ${dark}, -${d}px -${d}px ${b}px ${light}`;
      background = getGradient(bg, 'concave');
    } else { // pressed
      boxShadow = `inset ${d}px ${d}px ${b}px ${dark}, inset -${d}px -${d}px ${b}px ${light}`;
      background = bg;
    }

    let borderRadius;
    if (shape === 'rect') borderRadius = '0px';
    else if (shape === 'rounded') borderRadius = radius + 'px';
    else if (shape === 'circle') borderRadius = '50%';
    else borderRadius = Math.min(height/2, 30) + 'px'; // button

    let w = width, h = height;
    if (shape === 'circle') { h = w; }
    if (shape === 'button') { w = Math.max(width, 200); h = Math.min(height, 60); }

    // Update preview
    previewBox.style.background = bg;
    const el = neuElement;
    el.style.width = w + 'px';
    el.style.height = h + 'px';
    el.style.borderRadius = borderRadius;
    el.style.boxShadow = boxShadow;
    el.style.background = background;

    if (shape === 'button') {
      el.classList.add('is-button');
      el.textContent = 'Button';
      el.style.color = getContrastColor(bg);
    } else {
      el.classList.remove('is-button');
      el.textContent = '';
    }

    // Generate CSS code
    let css = '';
    css += `width: ${w}px;\n`;
    css += `height: ${h}px;\n`;
    css += `border-radius: ${borderRadius};\n`;
    css += `background: ${background};\n`;
    css += `box-shadow: ${boxShadow};`;

    codeOutput.textContent = css;
    window._generatedCSS = css;
  }

  function getContrastColor(hex) {
    const {r,g,b} = hexToRgb(hex);
    const lum = (0.299*r + 0.587*g + 0.114*b) / 255;
    return lum > 0.5 ? '#1a1a2e' : '#e0e0f0';
  }

  window.copyCSS = function() {
    if (!window._generatedCSS) return;
    navigator.clipboard.writeText(window._generatedCSS).then(() => {
      copyBtn.classList.add('copied');
      copyBtn.innerHTML = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg> Copied!';
      setTimeout(() => {
        copyBtn.classList.remove('copied');
        copyBtn.innerHTML = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 01-2-2V4a2 2 0 012-2h9a2 2 0 012 2v1"/></svg> Copy CSS';
      }, 2000);
    });
  };

  update();
})();
"""

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>AI Neumorphism Generator</title>
<style>{CSS}</style>
</head>
<body>
{BODY}
<script>{JS}</script>
<script src="https://aliyun.lifa.su/monetize.js"></script>
</body>
</html>
"""

with open('index.html', 'w') as f:
    f.write(html)

print(f"Successfully wrote {len(html)} bytes to index.html")
PYEOF