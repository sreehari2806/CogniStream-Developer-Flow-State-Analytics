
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

const sourceData = [
  { source: "GitHub", Events: 5 },
  { source: "Slack", Events: 4 },
  { source: "VS Code", Events: 9 },
];

const eventData = [
  { source: "GitHub", events: 5 },
  { source: "Slack", events: 4 },
  { source: "VS Code", events: 9 },
];

function App() {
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

        {/* Summary Metrics */}
        <Grid numItems={1} numItemsSm={2} numItemsLg={4} className="gap-6">

          <Col>
            <Card>
              <Text>Total Developer Events</Text>
              <Metric>18</Metric>
              <Text>Recorded events</Text>
            </Card>
          </Col>

          <Col>
            <Card>
              <Text>Developers</Text>
              <Metric>2</Metric>
              <Text>Unique developer IDs</Text>
            </Card>
          </Col>

          <Col>
            <Card>
              <Text>Connected Sources</Text>
              <Metric>3</Metric>
              <Text>GitHub, Slack, VS Code</Text>
            </Card>
          </Col>

          <Col>
            <Card>
              <Text>Latest Ingestion</Text>
              <Metric>8</Metric>
              <Text>New mock events ingested</Text>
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
