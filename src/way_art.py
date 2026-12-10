"""Small diagrams for the four ways to work."""
A, D, L, N = '#0F7FD6', '#005EA1', '#D5DEE8', '#06192C'
WAY_ART = {
 'task': f"""<svg viewBox="0 0 240 120" class="w-full h-auto" aria-hidden="true">
   <rect x="20" y="34" width="200" height="52" rx="12" fill="#fff" stroke="{L}"/>
   <circle cx="48" cy="60" r="13" fill="{A}"/><path d="M42 60l4.5 4.5L55 56" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
   <rect x="72" y="50" width="96" height="8" rx="4" fill="{N}" opacity=".85"/><rect x="72" y="64" width="62" height="7" rx="3.5" fill="{L}"/>
   <rect x="180" y="51" width="28" height="18" rx="9" fill="#E6F2FC"/><text x="194" y="64" font-size="10" font-weight="700" fill="{D}" text-anchor="middle">1×</text>
 </svg>""",
 'project': f"""<svg viewBox="0 0 240 120" class="w-full h-auto" aria-hidden="true">
   <line x1="28" y1="64" x2="200" y2="64" stroke="{L}" stroke-width="4" stroke-linecap="round"/>
   <line x1="28" y1="64" x2="146" y2="64" stroke="{A}" stroke-width="4" stroke-linecap="round"/>
   <circle cx="28" cy="64" r="9" fill="{A}"/><circle cx="87" cy="64" r="9" fill="{A}"/><circle cx="146" cy="64" r="9" fill="#fff" stroke="{A}" stroke-width="3"/>
   <text x="28" y="94" font-size="10" fill="#44505E" text-anchor="middle">Brief</text><text x="87" y="94" font-size="10" fill="#44505E" text-anchor="middle">Build</text><text x="146" y="94" font-size="10" fill="#44505E" text-anchor="middle">Review</text>
   <path d="M205 64V30" stroke="{N}" stroke-width="2.5" stroke-linecap="round"/><path d="M205 30h20l-6 8 6 8h-20z" fill="{N}"/>
   <text x="212" y="94" font-size="10" font-weight="700" fill="{N}" text-anchor="middle">Launch</text>
 </svg>""",
 'ongoing': f"""<svg viewBox="0 0 240 120" class="w-full h-auto" aria-hidden="true">
   <circle cx="120" cy="60" r="40" fill="none" stroke="{L}" stroke-width="8"/>
   <path d="M120 20a40 40 0 0 1 38 52" fill="none" stroke="{A}" stroke-width="8" stroke-linecap="round"/>
   <path d="M82 72a40 40 0 0 1 10-40" fill="none" stroke="{D}" stroke-width="8" stroke-linecap="round"/>
   <path d="M152 68l7 8 4-10z" fill="{A}"/>
   <text x="120" y="57" font-size="10" fill="#44505E" text-anchor="middle">Every</text><text x="120" y="71" font-size="13" font-weight="700" fill="{N}" text-anchor="middle">month</text>
   <text x="30" y="40" font-size="10" fill="#44505E">Store</text><text x="30" y="90" font-size="10" fill="#44505E">Ads</text>
   <text x="182" y="40" font-size="10" fill="#44505E">SEO</text><text x="182" y="90" font-size="10" fill="#44505E">Reports</text>
 </svg>""",
 'whitelabel': f"""<svg viewBox="0 0 240 120" class="w-full h-auto" aria-hidden="true">
   <rect x="66" y="16" width="128" height="80" rx="12" fill="{N}"/>
   <text x="186" y="31" font-size="10" font-weight="700" fill="#3FD0F0" text-anchor="end">ICP team</text>
   <rect x="168" y="44" width="18" height="6" rx="3" fill="#1E4266"/><rect x="168" y="56" width="12" height="6" rx="3" fill="#1E4266"/>
   <rect x="34" y="34" width="128" height="72" rx="12" fill="#fff" stroke="{L}"/>
   <circle cx="56" cy="56" r="10" fill="#E6F2FC"/><path d="M51 56h10M56 51v10" stroke="{A}" stroke-width="2.5" stroke-linecap="round"/>
   <text x="72" y="60" font-size="11" font-weight="700" fill="{N}">Your brand</text>
   <rect x="48" y="76" width="96" height="7" rx="3.5" fill="{L}"/><rect x="48" y="88" width="64" height="7" rx="3.5" fill="{L}"/>
 </svg>""",
}
