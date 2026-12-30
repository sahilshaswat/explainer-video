// Reusable Minimalist Documentary SVG Icons & Brand Identity Placeholders
// Strictly follows BSNL Documentary Master Visual Design System

export function bsnlIdentityBadge({ subtitle = 'BHARAT SANCHAR NIGAM LTD.', width = 260 } = {}) {
  return `
    <div style="
      width: ${width}px;
      padding: 20px 24px;
      border-radius: 16px;
      background: linear-gradient(145deg, rgba(32, 54, 82, 0.96) 0%, rgba(16, 30, 48, 0.95) 100%);
      border: 1.5px solid rgba(245, 130, 32, 0.72);
      box-shadow: 0 18px 46px rgba(0,0,0,0.55), 0 0 32px rgba(245, 130, 32, 0.18), inset 0 1px 0 rgba(255,255,255,0.12);
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
      gap: 8px;
    ">
      <div style="
        width: 52px; height: 52px; border-radius: 12px;
        background: linear-gradient(135deg, #F58220 0%, #FDBB30 100%);
        display: flex; align-items: center; justify-content: center;
        box-shadow: 0 6px 18px rgba(245,130,32,0.45);
      ">
        <svg width="30" height="30" viewBox="0 0 32 32" fill="none">
          <path d="M16 4V28M16 4L9 26M16 4L23 26M11 18H21M13 12H19" stroke="#07111F" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
          <circle cx="16" cy="4" r="2.2" fill="#07111F"/>
        </svg>
      </div>
      <div style="font-family: Inter, sans-serif; font-weight: 800; font-size: 32px; letter-spacing: 0.06em; color: #F5F7FA; line-height: 1;">
        BSNL
      </div>
      <div style="font-family: Inter, sans-serif; font-weight: 600; font-size: 10.5px; letter-spacing: 0.12em; color: #FDBB30;">
        ${subtitle}
      </div>
    </div>
  `;
}

export function jioIdentityBadge({ subtitle = 'DIGITAL 4G NETWORK', width = 260 } = {}) {
  return `
    <div style="
      width: ${width}px;
      padding: 20px 24px;
      border-radius: 16px;
      background: linear-gradient(145deg, rgba(14, 42, 78, 0.96) 0%, rgba(10, 24, 46, 0.95) 100%);
      border: 1.5px solid rgba(0, 212, 255, 0.72);
      box-shadow: 0 18px 46px rgba(0,0,0,0.55), 0 0 34px rgba(0, 212, 255, 0.22), inset 0 1px 0 rgba(255,255,255,0.12);
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
      gap: 8px;
    ">
      <div style="
        width: 52px; height: 52px; border-radius: 50%;
        background: linear-gradient(135deg, #0066CC 0%, #00D4FF 100%);
        display: flex; align-items: center; justify-content: center;
        box-shadow: 0 6px 20px rgba(0,212,255,0.45);
      ">
        <svg width="28" height="28" viewBox="0 0 32 32" fill="none">
          <circle cx="16" cy="16" r="10" stroke="#F5F7FA" stroke-width="2.4"/>
          <path d="M10 16H22M16 10V22" stroke="#F5F7FA" stroke-width="2.4" stroke-linecap="round"/>
        </svg>
      </div>
      <div style="font-family: Inter, sans-serif; font-weight: 800; font-size: 32px; letter-spacing: 0.04em; color: #F5F7FA; line-height: 1;">
        Jio
      </div>
      <div style="font-family: Inter, sans-serif; font-weight: 600; font-size: 10.5px; letter-spacing: 0.14em; color: #00D4FF;">
        ${subtitle}
      </div>
    </div>
  `;
}

export const ICONS = {
  tower: (color = '#F58220', size = 44) => `
    <svg width="${size}" height="${size}" viewBox="0 0 48 48" fill="none">
      <path d="M24 8L14 40M24 8L34 40M17 29H31M19.5 20H28.5M12 40H36" stroke="${color}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="24" cy="8" r="2.8" fill="${color}"/>
      <path d="M17 11C15 13 15 16 17 18M31 11C33 13 33 16 31 18" stroke="${color}" stroke-width="2.2" stroke-linecap="round" opacity="0.8"/>
    </svg>`,
  network: (color = '#FDBB30', size = 44) => `
    <svg width="${size}" height="${size}" viewBox="0 0 48 48" fill="none">
      <circle cx="24" cy="24" r="5" fill="${color}"/>
      <circle cx="10" cy="14" r="3.5" stroke="${color}" stroke-width="2.2"/>
      <circle cx="38" cy="14" r="3.5" stroke="${color}" stroke-width="2.2"/>
      <circle cx="12" cy="36" r="3.5" stroke="${color}" stroke-width="2.2"/>
      <circle cx="36" cy="36" r="3.5" stroke="${color}" stroke-width="2.2"/>
      <path d="M20 21L13 16M28 21L35 16M20 27L14.5 33.5M28 27L33.5 33.5" stroke="${color}" stroke-width="2.2" stroke-linecap="round"/>
    </svg>`,
  users: (color = '#F58220', size = 44) => `
    <svg width="${size}" height="${size}" viewBox="0 0 48 48" fill="none">
      <circle cx="24" cy="16" r="5.5" stroke="${color}" stroke-width="2.5"/>
      <path d="M13 36C13 30 17.8 26 24 26C30.2 26 35 30 35 36" stroke="${color}" stroke-width="2.5" stroke-linecap="round"/>
      <circle cx="11" cy="20" r="3.5" stroke="${color}" stroke-width="2" opacity="0.75"/>
      <path d="M5 35C5.5 31 8 28.5 11.5 28" stroke="${color}" stroke-width="2" stroke-linecap="round" opacity="0.75"/>
      <circle cx="37" cy="20" r="3.5" stroke="${color}" stroke-width="2" opacity="0.75"/>
      <path d="M43 35C42.5 31 40 28.5 36.5 28" stroke="${color}" stroke-width="2" stroke-linecap="round" opacity="0.75"/>
    </svg>`,
  govt: (color = '#FDBB30', size = 44) => `
    <svg width="${size}" height="${size}" viewBox="0 0 48 48" fill="none">
      <path d="M8 18L24 9L40 18H8Z" stroke="${color}" stroke-width="2.4" stroke-linejoin="round"/>
      <path d="M13 18V35M20.3 18V35M27.7 18V35M35 18V35M8 35H40M6 39H42" stroke="${color}" stroke-width="2.4" stroke-linecap="round"/>
    </svg>`,
  data: (color = '#00D4FF', size = 40) => `
    <svg width="${size}" height="${size}" viewBox="0 0 48 48" fill="none">
      <path d="M14 34V18M24 34V12M34 34V22" stroke="${color}" stroke-width="3.2" stroke-linecap="round"/>
      <path d="M10 14C17 7 31 7 38 14" stroke="${color}" stroke-width="2.2" stroke-linecap="round" opacity="0.7"/>
    </svg>`,
  video: (color = '#00D4FF', size = 40) => `
    <svg width="${size}" height="${size}" viewBox="0 0 48 48" fill="none">
      <rect x="7" y="12" width="34" height="24" rx="5" stroke="${color}" stroke-width="2.5"/>
      <path d="M21 19L30 24L21 29V19Z" fill="${color}"/>
    </svg>`,
  download: (color = '#00D4FF', size = 40) => `
    <svg width="${size}" height="${size}" viewBox="0 0 48 48" fill="none">
      <path d="M24 10V30M24 30L16 22M24 30L32 22" stroke="${color}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M10 36H38" stroke="${color}" stroke-width="2.8" stroke-linecap="round"/>
    </svg>`,
  social: (color = '#00D4FF', size = 40) => `
    <svg width="${size}" height="${size}" viewBox="0 0 48 48" fill="none">
      <path d="M10 13H38V31H22L14 37V31H10V13Z" stroke="${color}" stroke-width="2.5" stroke-linejoin="round"/>
      <circle cx="18" cy="22" r="2" fill="${color}"/>
      <circle cx="24" cy="22" r="2" fill="${color}"/>
      <circle cx="30" cy="22" r="2" fill="${color}"/>
    </svg>`,
};
