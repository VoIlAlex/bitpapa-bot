// Relative by default: nginx, or the Vite dev server, passes /api to the config server.
export const API_URL = import.meta.env.VITE_API_URL || "/api/v1";
export const ME_URL = API_URL + "/auth/me/";
export const TOKEN_URL = API_URL + "/auth/token/";
export const TOKEN_REFRESH_URL = API_URL + "/auth/token/refresh/";
export const OFFERS_URL = API_URL + "/offers/";
