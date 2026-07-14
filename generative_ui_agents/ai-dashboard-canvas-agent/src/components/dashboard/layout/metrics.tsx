import { PinnedMetricCard } from "@/components/dashboard/metrics";
import { AgentState, AgentSetState, Metric } from "@/lib/types";
import { Button } from "@/components/ui/button";
import { Plus } from "lucide-react";

interface PinnedMetricsProps {
  state: AgentState;
  setState: AgentSetState<AgentState>;
}

const CreateDefaultMetric = (): Metric => {
  return {
    id: `metric_${Math.floor(Math.random() * 100000)}`,
    title: "新指标",
    value: "0",
    hint: "",
    icon: "custom" as const,
  };
};

export const PinnedMetrics = ({ state, setState }: PinnedMetricsProps) => {
  return (
    <>
      <div className="flex items-center justify-between">
        <h2 className="text-lg font-bold">固定指标</h2>
        <Button
          size="sm"
          variant="suggestion"
          onClick={() => {
            setState((prev) => ({
              title: prev?.title ?? "Dashboard",
              charts: prev?.charts ?? [],
              pinnedMetrics: [
                ...(prev?.pinnedMetrics ?? []),
                CreateDefaultMetric(),
              ],
            }));
          }}
        >
          <Plus className="size-4 mr-1" /> 添加指标
        </Button>
      </div>
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
        {state.pinnedMetrics?.map((m, i) => (
          <PinnedMetricCard key={i} pinnedMetric={m} setState={setState} />
        ))}
      </div>
    </>
  );
};
