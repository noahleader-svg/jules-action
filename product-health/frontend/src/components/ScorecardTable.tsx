import type { Launch } from '../types';

interface ScorecardTableProps {
  launches: Launch[];
}

export function ScorecardTable({ launches }: ScorecardTableProps) {
  return (
    <div className="overflow-x-auto p-6">
      <table className="min-w-full bg-white text-sm text-left border-collapse">
        <thead className="bg-gray-50 text-gray-600 font-medium border-b border-gray-200">
          <tr>
            <th className="px-6 py-4 w-1/4">Product Feature & Launch Detail<br/><span className="text-xs font-normal text-gray-400">(launch type | readiness doc | ETA)</span></th>
            <th className="px-6 py-4">Target Customers<br/><span className="text-xs font-normal text-gray-400 text-yellow-600">(TAM % | Sector)</span></th>
            <th className="px-6 py-4">Customer Value<br/><span className="text-xs font-normal text-blue-500">L90d uplift | Rev uplift | 90d churn</span></th>
            <th className="px-6 py-4">Customer Pain<br/><span className="text-xs font-normal text-blue-500">Contact rate | Escalation Rate</span></th>
            <th className="px-6 py-4">Google Value<br/><span className="text-xs font-normal text-green-600">Rev uplift | uplift variance | Dev cost</span></th>
            <th className="px-6 py-4">Effort to Adopt<br/><span className="text-xs font-normal text-green-600">Win rate | Time to implement</span></th>
          </tr>
        </thead>
        <tbody className="divide-y divide-gray-100">
          {launches.map((launch) => (
            <tr key={launch.id} className={launch.detail.is_p0 ? "bg-blue-50/50 border-t border-b border-blue-100" : "hover:bg-gray-50 border-b border-dashed border-gray-200"}>
              <td className="px-6 py-4 align-top">
                <div className="font-medium text-gray-900">
                  {launch.detail.is_p0 && <span className="font-bold text-blue-600 mr-1">(P0)</span>}
                  {launch.detail.name}
                </div>
                <div className="text-xs text-gray-500 mt-1 leading-relaxed">
                  {launch.detail.type}<br/>
                  <a href="#" className="text-blue-500 underline hover:text-blue-700">{launch.detail.readiness_link}</a>
                </div>
                 <div className="text-xs text-gray-500 mt-1">
                    {launch.detail.date}<br/>
                    ({launch.detail.status})
                </div>
              </td>
              <td className="px-6 py-4 align-top">
                <div className="font-medium text-gray-900">{launch.target.tam_percentage}% | {launch.target.sector}</div>
              </td>
              <td className="px-6 py-4 align-top">
                <div className="flex items-center gap-1 font-medium">
                  <span className={getColor(launch.customer_value.uplift_l90d, true)}>+{launch.customer_value.uplift_l90d}%</span>
                  <span className="text-gray-300">|</span>
                  <span className={getColor(launch.customer_value.rev_uplift, true)}>+{launch.customer_value.rev_uplift}%</span>
                  <span className="text-gray-300">|</span>
                  <span className={getRiskColor(launch.customer_value.churn_risk)}>{launch.customer_value.churn_risk}</span>
                </div>
              </td>
              <td className="px-6 py-4 align-top">
                 <div className="flex items-center gap-1 font-medium">
                  <span className={getPainColor(launch.customer_pain.contact_rate)}>{launch.customer_pain.contact_rate}%</span>
                  <span className="text-gray-300">|</span>
                  <span className={getPainColor(launch.customer_pain.escalation_rate)}>{launch.customer_pain.escalation_rate}%</span>
                </div>
              </td>
              <td className="px-6 py-4 align-top">
                <div className="flex items-center gap-1 font-medium">
                  <span className={getRevColor(launch.google_value.rev_uplift)}>{launch.google_value.rev_uplift}</span>
                  <span className="text-gray-300">|</span>
                  <span className="text-gray-600">{launch.google_value.uplift_variance}</span>
                  <span className="text-gray-300">|</span>
                  <span className="text-gray-600">{launch.google_value.dev_cost}</span>
                </div>
              </td>
              <td className="px-6 py-4 align-top">
                <div className="flex items-center gap-1 font-medium">
                  <span className={getColor(launch.effort.win_rate, true)}>{launch.effort.win_rate}%</span>
                  <span className="text-gray-300">|</span>
                  <span className="text-gray-600">{launch.effort.time_to_implement}</span>
                </div>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

// Helpers
function getColor(value: number, higherIsBetter: boolean) {
  if (value === 0) return "text-green-600"; // Assume 0% uplift is neutral/ok
  if (higherIsBetter) return value > 0 ? "text-green-600" : "text-red-600";
  return value > 5 ? "text-red-600" : "text-green-600";
}

function getRiskColor(risk: string) {
    if (risk === "Low") return "text-green-600";
    if (risk === "Med") return "text-yellow-600";
    if (risk === "High") return "text-red-600";
    return "text-gray-500";
}

function getPainColor(value: number) {
    if (value < 5) return "text-green-600";
    if (value < 10) return "text-yellow-600";
    return "text-red-600";
}

function getRevColor(value: string) {
    if (value === "TBC") return "text-gray-500";
    if (value.startsWith("+")) return "text-green-600";
    return "text-gray-900";
}
