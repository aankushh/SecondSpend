export interface NavItem {
  name: string
  path: string
  title: string
  icon: string
  /** What the module will eventually cover; shown on its placeholder page. */
  purpose: string
}

export const navItems: NavItem[] = [
  { name: 'overview', path: '/', title: 'Overview', icon: 'mdi-view-dashboard-outline', purpose: '' },
  { name: 'jurisdictions', path: '/jurisdictions', title: 'Jurisdictions', icon: 'mdi-map-marker-radius-outline', purpose: 'Administrative areas, wards and the authorities responsible for them.' },
  { name: 'grievances', path: '/grievances', title: 'Grievances', icon: 'mdi-message-alert-outline', purpose: 'Civic issues reported by residents and their handling.' },
  { name: 'sources', path: '/sources', title: 'Sources & Evidence', icon: 'mdi-file-document-multiple-outline', purpose: 'Official sources, documents and the evidence drawn from them.' },
  { name: 'investigations', path: '/investigations', title: 'Investigations', icon: 'mdi-magnify-scan', purpose: 'Structured, evidence-backed inquiries into civic questions.' },
  { name: 'finance', path: '/finance', title: 'Finance', icon: 'mdi-cash-multiple', purpose: 'Public budgets, tenders and expenditure records.' },
  { name: 'reports', path: '/reports', title: 'Reports', icon: 'mdi-file-chart-outline', purpose: 'Reviewed reports built from verified evidence.' },
  { name: 'administration', path: '/administration', title: 'Administration', icon: 'mdi-cog-outline', purpose: 'Users, roles and system settings.' },
]
