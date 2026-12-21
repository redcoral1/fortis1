import { BrowserRouter, Navigate, NavLink, Outlet, Route, Routes, useNavigate } from 'react-router-dom';
import { AuthProvider, useAuth } from './auth/AuthContext.jsx';
import ProtectedRoute from './auth/ProtectedRoute.jsx';
import ConsentPage from './pages/ConsentPage.jsx';
import HomePage from './pages/HomePage.jsx';
import LoginPage from './pages/LoginPage.jsx';
import NotificationsPage from './pages/NotificationsPage.jsx';
import PasswordResetPage from './pages/PasswordResetPage.jsx';
import SearchPage from './pages/SearchPage.jsx';
import SignupPage from './pages/SignupPage.jsx';

function Brand() {
  return (
    <span className="brand" aria-label="Fortis1">
      <svg className="brand-mark" viewBox="0 0 32 32" role="img" aria-label="Fortis mark">
        <path d="M14 3h4v10h10v4H18v12h-4V17H4v-4h10z" fill="currentColor" />
        <circle cx="16" cy="16" r="14" fill="none" stroke="currentColor" strokeWidth="1.5" />
      </svg>
      <span className="brand-name">Fortis1</span>
    </span>
  );
}

function AppShell() {
  const { user, signOut } = useAuth();
  const navigate = useNavigate();

  const handleSignOut = async () => {
    try {
      await signOut();
    } finally {
      navigate('/login', { replace: true });
    }
  };

  return (
    <div className="app-shell">
      <header className="site-header">
        <div className="header-inner">
          <Brand />
          <nav className="site-nav" aria-label="Main navigation">
            <NavLink className={({ isActive }) => `nav-link${isActive ? ' is-active' : ''}`} to="/" end>Home</NavLink>
            <NavLink className={({ isActive }) => `nav-link${isActive ? ' is-active' : ''}`} to="/search">Find care</NavLink>
            <NavLink className={({ isActive }) => `nav-link${isActive ? ' is-active' : ''}`} to="/notifications">Notifications</NavLink>
            <NavLink className={({ isActive }) => `nav-link${isActive ? ' is-active' : ''}`} to="/consent">Consent</NavLink>
          </nav>
          <div className="user-menu">
            <span className="user-email" title={user?.email ?? ''}>{user?.email ?? 'Signed in'}</span>
            <button className="logout-button" type="button" data-testid="logout-button" onClick={handleSignOut}>Sign out</button>
          </div>
        </div>
      </header>
      <main className="main-content">
        <Outlet />
      </main>
    </div>
  );
}

function PublicShell() {
  const { user, acceptAuthentication } = useAuth();
  return (
    <div className="app-shell">
      <header className="site-header">
        <div className="header-inner">
          <Brand />
          <nav className="site-nav public-nav" aria-label="Account navigation">
            <NavLink className={({ isActive }) => `nav-link${isActive ? ' is-active' : ''}`} to="/login">Sign in</NavLink>
            <NavLink className={({ isActive }) => `nav-link${isActive ? ' is-active' : ''}`} to="/signup">Create account</NavLink>
          </nav>
        </div>
      </header>
      <main className="main-content public-main">
        {user ? <Navigate to="/" replace /> : <Outlet context={{ acceptAuthentication }} />}
      </main>
    </div>
  );
}

function LoginRoute() {
  const { acceptAuthentication } = useAuth();
  return <LoginPage onAuthenticated={acceptAuthentication} />;
}

function SignupRoute() {
  const { acceptAuthentication } = useAuth();
  return <SignupPage onAuthenticated={acceptAuthentication} />;
}

function AppRoutes() {
  return (
    <Routes>
      <Route element={<PublicShell />}>
        <Route path="/login" element={<LoginRoute />} />
        <Route path="/signup" element={<SignupRoute />} />
        <Route path="/password-reset" element={<PasswordResetPage />} />
      </Route>
      <Route element={<ProtectedRoute />}>
        <Route element={<AppShell />}>
          <Route index element={<HomePage />} />
          <Route path="search" element={<SearchPage />} />
          <Route path="consent" element={<ConsentPage />} />
          <Route path="notifications" element={<NotificationsPage />} />
        </Route>
      </Route>
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}

export default function App() {
  return (
    <BrowserRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
      <AuthProvider>
        <AppRoutes />
      </AuthProvider>
    </BrowserRouter>
  );
}
