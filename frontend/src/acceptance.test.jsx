import { beforeEach, describe, expect, it, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { getPreferences, recordSearchClick, searchCatalog } from './services/api.js';
import SearchPage from './pages/SearchPage.jsx';

vi.mock('./services/api.js', () => ({
  getPreferences: vi.fn(),
  recordSearchClick: vi.fn(),
  searchCatalog: vi.fn()
}));

beforeEach(async () => {
  vi.clearAllMocks();
  getPreferences.mockResolvedValue({
    preferred_unit_id: 12,
    online_consultation_preferred: false
  });
  recordSearchClick.mockResolvedValue({
    id: 41,
    search_id: 15,
    event_type: 'click',
    entity_type: 'doctor',
    entity_id: 7
  });
});

describe('Fortis discovery acceptance journeys', () => {
  it('submits a natural-language search with the saved unit and renders distinct API result groups', async () => {
    const user = userEvent.setup();
    searchCatalog.mockResolvedValue({
      search_id: 15,
      query: 'heart pain',
      sample_data: true,
      groups: {
        doctors: [{
          id: 7,
          name: 'Dr Maya Sen',
          category: 'doctor',
          description: 'Cardiology consultation',
          location_name: 'Fortis Bengaluru',
          unit_id: 12,
          designation: 'Senior Consultant',
          is_sample: true
        }],
        specialties: [{
          id: 8,
          name: 'Cardiology',
          category: 'specialty',
          description: 'Heart care',
          location_name: 'Fortis Bengaluru',
          unit_id: 12,
          designation: null,
          is_sample: true
        }],
        services: [{
          id: 9,
          name: 'Cardiac consultation',
          category: 'service',
          description: 'Specialist heart care',
          location_name: 'Fortis Bengaluru',
          unit_id: 12,
          designation: null,
          is_sample: true
        }],
        packages: [{
          id: 10,
          name: 'Heart health check',
          category: 'package',
          description: 'A cardiac screening package',
          location_name: 'Fortis Bengaluru',
          unit_id: 12,
          designation: null,
          is_sample: true
        }],
        blogs: [{
          id: 11,
          name: 'Understanding heart health',
          category: 'blog',
          description: 'A guide to heart health',
          location_name: '',
          unit_id: null,
          designation: null,
          is_sample: true
        }],
        videos: [{
          id: 12,
          name: 'Heart care explained',
          category: 'video',
          description: 'A Fortis health video',
          location_name: '',
          unit_id: null,
          designation: null,
          is_sample: true
        }]
      }
    });

    render(<MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}><SearchPage /></MemoryRouter>);
    expect(await screen.findByRole('heading', { name: 'Search' })).toBeInTheDocument();

    await user.type(await screen.findByRole('searchbox', { name: 'What care are you looking for?' }), 'heart pain');
    await user.click(await screen.findByRole('button', { name: 'Search' }));

    expect(await screen.findByRole('heading', { name: 'Dr Maya Sen' })).toBeInTheDocument();
    expect(searchCatalog).toHaveBeenCalledWith({
      q: 'heart pain',
      preferred_unit_id: 12,
      include_content: true
    });
    expect(await screen.findByRole('heading', { name: 'Cardiology' })).toBeInTheDocument();
    expect(await screen.findByRole('heading', { name: 'Services' })).toBeInTheDocument();
    expect(await screen.findByRole('heading', { name: 'Packages' })).toBeInTheDocument();
    expect(await screen.findByRole('heading', { name: 'Health articles' })).toBeInTheDocument();
    expect(await screen.findByRole('heading', { name: 'Videos' })).toBeInTheDocument();
    expect(await screen.findByText('Heart health check')).toBeInTheDocument();
    expect((await screen.findAllByTestId('sample-data-label')).length).toBeGreaterThan(0);
  });

  it('records a click against the returned search and selected result', async () => {
    const user = userEvent.setup();
    searchCatalog.mockResolvedValue({
      search_id: 15,
      query: 'cardiology',
      sample_data: true,
      groups: {
        doctors: [{
          id: 7,
          name: 'Dr Maya Sen',
          category: 'doctor',
          description: 'Heart specialist',
          location_name: 'Fortis Bengaluru',
          unit_id: 12,
          designation: 'Senior Consultant',
          is_sample: true
        }],
        specialties: [],
        services: [],
        packages: [],
        blogs: [],
        videos: []
      }
    });

    render(<MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}><SearchPage /></MemoryRouter>);
    expect(await screen.findByRole('heading', { name: 'Search' })).toBeInTheDocument();
    await user.type(await screen.findByRole('searchbox', { name: 'What care are you looking for?' }), 'cardiology');
    await user.click(await screen.findByRole('button', { name: 'Search' }));
    expect(await screen.findByRole('heading', { name: 'Dr Maya Sen' })).toBeInTheDocument();

    await user.click(await screen.findByRole('button', { name: 'View Dr Maya Sen' }));

    expect(await screen.findByRole('status')).toHaveTextContent('Selection recorded for Dr Maya Sen.');
    expect(recordSearchClick).toHaveBeenCalledWith(15, {
      entity_type: 'doctor',
      entity_id: 7
    });
  });

  it('shows search validation and makes no catalog request for an empty query', async () => {
    const user = userEvent.setup();
    render(<MemoryRouter future={{ v7_startTransition: true, v7_relativeSplatPath: true }}><SearchPage /></MemoryRouter>);
    expect(await screen.findByRole('heading', { name: 'Search' })).toBeInTheDocument();

    await user.click(await screen.findByRole('button', { name: 'Search' }));

    expect(await screen.findByRole('alert')).toHaveTextContent('Enter a search term between 1 and 500 characters.');
    expect(searchCatalog).not.toHaveBeenCalled();
  });
});