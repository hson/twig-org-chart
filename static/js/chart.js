import {
  DOUBLE_CLICK_WINDOW_MS,
  getState,
  setChart,
  setSelectedNode,
  clearSelectedNode,
} from './state.js';
import { getRequiredNodeHeight } from './chartUtils.js';
import { renderNodeContent } from './nodeTemplate.js';

let lastNodeClick = { id: null, time: 0 };

function getChartContainer() {
  return document.querySelector('.chart-container');
}

function getChartHeight() {
  const container = getChartContainer();
  return container ? container.clientHeight : 900;
}

function getChartWidth() {
  const container = getChartContainer();
  return container ? container.clientWidth : 1400;
}

function clearHighlight() {
  const state = getState();
  if (!state.chart) {
    return;
  }
  state.chart.data().forEach((node) => {
    node._highlighted = false;
  });
}

export function initChart(data, onNodeDoubleClick) {
  const chart = new d3.OrgChart()
    .container('.chart-container')
    .data(data)
    .svgWidth(getChartWidth())
    .svgHeight(getChartHeight())
    .nodeHeight((d) => {
      const requested = Number(d.data.size) || 0;
      const required = getRequiredNodeHeight(d.data);
      return Math.max(requested, required, 125);
    })
    .nodeWidth(() => 250)
    .initialZoom(0.7)
    .childrenMargin(() => 80)
    .compactMarginBetween(() => 15)
    .compactMarginPair(() => 160)
    .linkUpdate(function (d) {
      d3.select(this)
        .attr('stroke', (edge) => edge.data._upToTheRootHighlighted ? '#14760D' : '#2CAAE5')
        .attr('stroke-width', (edge) => edge.data._upToTheRootHighlighted ? 15 : 1);

      if (d.data._upToTheRootHighlighted) {
        d3.select(this).raise();
      }
    })
    .nodeContent((d) => renderNodeContent(d.data, d.width, d.height))
    .nodeUpdate(function () {
      const nodeRect = d3.select(this).select('.node-rect');
      if (nodeRect.node()) {
        nodeRect
          .attr('stroke', (d) => d.data._highlighted || d.data._upToTheRootHighlighted ? '#14760D' : '#ddd')
          .attr('stroke-width', (d) => d.data._highlighted || d.data._upToTheRootHighlighted ? 4 : 1);
      }
    })
    .onNodeClick((d) => {
      if (!d) {
        return;
      }

      const nodeData = d.data || d;
      const now = Date.now();
      const isDoubleClick = lastNodeClick.id === nodeData.id && (now - lastNodeClick.time) <= DOUBLE_CLICK_WINDOW_MS;

      clearHighlight();
      d._highlighted = true;
      setSelectedNode(d);
      chart.render();

      if (isDoubleClick) {
        onNodeDoubleClick();
        lastNodeClick = { id: null, time: 0 };
        return;
      }

      lastNodeClick = { id: nodeData.id, time: now };
    })
    .render();
  setChart(chart);

  window.addEventListener('resize', () => {
    chart.svgWidth(getChartWidth()).svgHeight(getChartHeight()).render();
  });
}

export function clearNodeHighlight() {
  clearHighlight();
  clearSelectedNode();
}
