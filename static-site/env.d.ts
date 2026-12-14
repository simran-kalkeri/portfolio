// Build-time settings for the GitHub Pages build.
interface ImportMetaEnv {
  /** Address of the deployed /api/chat route. When unset, the guide answers from the notes only. */
  readonly VITE_GUIDE_API?: string;
}
