import axios from 'axios'

const client = axios.create({
  baseURL: 'http://127.0.0.1:8000',
  headers: { 'Content-Type': 'application/json' },
})

// Unwrap the standard { success, data, message } envelope.
const unwrap = (res) => res.data.data

export const getTeams     = () => client.get('/teams/').then(unwrap)
export const getMatches   = () => client.get('/matches/').then(unwrap)
export const getStandings = () => client.get('/standings/').then(unwrap)

export default client
