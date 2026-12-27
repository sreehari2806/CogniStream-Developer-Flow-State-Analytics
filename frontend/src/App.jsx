
import { useEffect, useState } from "react";

import {
  Card,
  Title,
  Text,
  Metric,
  Grid,
  Col,
  BarChart,
  DonutChart,
} from "@tremor/react";

const API_BASE_URL = "http://127.0.0.1:8000";

function App() {
  const [summary, setSummary] = useState(null);
  const [sourceData, setSourceData] = useState([]);
  const [eventData, setEventData] = useState([]);
  const [eventTypes, setEventTypes] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function fetchDashboardData() {
      try {
        setLoading(true);
        setError("");

        const [summaryResponse, sourceResponse, typeResponse] =
          await Promise.all([
            fetch(`${API_BASE_URL}/api/metrics/summary`),
            fetch(`${API_BASE_URL}/api/metrics/events-by-source`),
            fetch(`${API_BASE_URL}/api/metrics/events-by-type`),
          ]);

        if (
          !summaryResponse.ok ||
          !sourceResponse.ok ||
          !typeResponse.ok
        ) {
          throw new Error("Unable to retrieve dashboard data.");
        }

        const summaryResult = await summaryResponse.json();
        const sourceResult = await sourceResponse.json();
        const typeResult = await typeResponse.json();

        setSummary(summaryResult);

        setSourceData(
          sourceResult.events_by_source.map((item) => ({
            source: item.source,
            Events: item.total_events,
          }))
        );

        setEventData(
          sourceResult.events_by_source.map((item) => ({
            source: item.source,
            events: item.total_events,
          }))
        );

        setEventTypes(typeResult.events_by_type);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }

    fetchDashboardData();
  }, []);

  return (
    <main className="min-h-screen bg-gray-50 p-6 md:p-10">
      <div className="mx-auto max-w-7xl">

        {/* Dashboard Header */}

        <header className="mb-10 flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
          <div>
            <div className="mb-3 flex items-center gap-3">
              <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-blue-600 text-xl font-bold text-white shadow-lg">
                C
              </div>

              <div>
                <h1 className="text-3xl font-bold tracking-tight text-gray-900">
                  CogniStream
                </h1>

                <p className="text-sm font-medium text-gray-500">
                  Developer Analytics Platform
                </p>
              </div>
            </div>

            <p className="text-base text-gray-600">
              Developer Flow-State & Cognitive Load Analytics
            </p>

            <p className="mt-1 text-sm text-gray-500">
              Monitor developer activity, interruptions and workflow patterns.
            </p>
          </div>

          <div className="self-start rounded-full border border-blue-200 bg-blue-50 px-4 py-2 text-sm font-medium text-blue-700 sm:self-center">
            ● Synthetic Dataset
          </div>
        </header>

        {/* Loading and Error Messages */}

        {loading && (
          <p className="mb-6 text-sm text-blue-600">
            Loading analytics from ClickHouse...
          </p>
        )}

        {error && (
          <p className="mb-6 rounded-lg bg-red-50 p-4 text-sm text-red-600">
            Error: {error}
          </p>
        )}

        {/* Summary Metrics */}

        <Grid numItems={1} numItemsSm={2} numItemsLg={3} className="gap-6">

          <Col>
            <Card>
              <Text>Total Developer Events</Text>
              <Metric>{summary?.total_events ?? "--"}</Metric>
              <Text>Recorded events</Text>
            </Card>
          </Col>

          <Col>
            <Card>
              <Text>Developers</Text>
              <Metric>{summary?.total_developers ?? "--"}</Metric>
              <Text>Unique developer IDs</Text>
            </Card>
          </Col>

          <Col>
            <Card>
              <Text>Connected Sources</Text>
              <Metric>{loading ? "--" : sourceData.length}</Metric>
              <Text>GitHub, Slack, VSCode</Text>
            </Card>
          </Col>

          <Col>
            <Card>
              <Text>Event Types</Text>
              <Metric>{loading ? "--" : eventTypes.length}</Metric>
              <Text>Recorded event categories</Text>
            </Card>
          </Col>

          <Col>
            <Card>
              <Text>Total Commits</Text>
              <Metric>{summary?.total_commits ?? "--"}</Metric>
              <Text>Recorded commits</Text>
            </Card>
          </Col>
          <Col>
            <Card>
              <Text>Coding Hours</Text>
              <Metric>{summary?.total_coding_hours ?? "--"}</Metric>
              <Text>Recorded coding duration</Text>
            </Card>
          </Col>
        </Grid>

        {/* Analytics Charts */}

        <Grid numItems={1} numItemsLg={2} className="mt-8 gap-6">

          <Col>
            <Card>
              <Title>Events by Source</Title>
              <Text>Distribution of developer activity</Text>

              <BarChart
                className="mt-6 h-72"
                data={sourceData}
                index="source"
                categories={["Events"]}
                colors={["blue"]}
                yAxisWidth={40}
              />
            </Card>
          </Col>

          <Col>
            <Card>
              <Title>Source Distribution</Title>
              <Text>Share of total recorded events</Text>

              <DonutChart
                className="mt-6 h-72"
                data={eventData}
                category="events"
                index="source"
                colors={["blue", "violet", "cyan"]}
                valueFormatter={(value) => `${value} events`}
              />
            </Card>
          </Col>

        </Grid>

        {/* Footer */}

        <footer className="mt-10 border-t border-gray-200 pt-6 text-center">
          <p className="font-semibold text-gray-700">
            CogniStream | Developer Flow-State Analytics
          </p>

          <p className="mt-1 text-sm text-gray-500">
            Currently displaying synthetic project data
          </p>
        </footer>

      </div>
    </main>
  );
}

export default App;
