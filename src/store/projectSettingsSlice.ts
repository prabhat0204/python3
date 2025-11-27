import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import { RootState } from '../store';

interface ProjectSettings {
  id: string;
  name: string;
  description: string;
  updatedAt: string;
}

interface ProjectSettingsState {
  settings: ProjectSettings | null;
  loading: boolean;
  error: string | null;
}

const initialState: ProjectSettingsState = {
  settings: null,
  loading: false,
  error: null,
};

export const fetchProjectSettings = createAsyncThunk<ProjectSettings, string>(
  'projectSettings/fetchProjectSettings',
  async (projectId) => {
    const response = await fetch(`/api/projects/${projectId}/settings`);
    if (!response.ok) {
      throw new Error('Failed to fetch project settings');
    }
    return response.json();
  }
);

export const updateProjectSettings = createAsyncThunk<ProjectSettings, ProjectSettings>(
  'projectSettings/updateProjectSettings',
  async (settings) => {
    const response = await fetch(`/api/projects/${settings.id}/settings`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(settings),
    });
    if (!response.ok) {
      throw new Error('Failed to update project settings');
    }
    return response.json();
  }
);

const projectSettingsSlice = createSlice({
  name: 'projectSettings',
  initialState,
  reducers: {},
  extraReducers: (builder) => {
    builder
      .addCase(fetchProjectSettings.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(fetchProjectSettings.fulfilled, (state, action) => {
        state.loading = false;
        state.settings = action.payload;
      })
      .addCase(fetchProjectSettings.rejected, (state, action) => {
        state.loading = false;
        state.error = action.error.message || 'Failed to fetch project settings';
      })
      .addCase(updateProjectSettings.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(updateProjectSettings.fulfilled, (state, action) => {
        state.loading = false;
        state.settings = action.payload;
      })
      .addCase(updateProjectSettings.rejected, (state, action) => {
        state.loading = false;
        state.error = action.error.message || 'Failed to update project settings';
      });
  },
});

export const selectProjectSettings = (state: RootState) => state.projectSettings;

export default projectSettingsSlice.reducer;