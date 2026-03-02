import { state, DOUBLE_CLICK_WINDOW_MS } from './state.js';

let lastNodeClick = { id: null, time: 0 };

function estimateWrappedLines(text, maxCharsPerLine) {
  if (!text) {
    return 1;
  }
  return Math.max(1, Math.ceil(String(text).length / maxCharsPerLine));
}

function getRequiredNodeHeight(nodeData) {
  const nameLines = estimateWrappedLines(nodeData.name, 18);
  const headLines = estimateWrappedLines(nodeData.head, 22);
  const members = Array.isArray(nodeData.members) ? nodeData.members : [];
  const memberLines = members.reduce((sum, member) => sum + estimateWrappedLines(member, 26), 0);

  return 70 + (nameLines * 24) + (headLines * 20) + (memberLines * 18);
}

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
  if (!state.chart) {
    return;
  }
  state.chart.data().forEach((node) => {
    node._highlighted = false;
  });
}

export function initChart(data, onNodeDoubleClick) {
  state.chart = new d3.OrgChart()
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
    .nodeContent((d) => `
      <div class="node-outer" style="width:${d.width}px;height:${d.height}px;margin:0;padding:0;box-sizing:border-box;">
        <div class="node-inner" style="width:100%;height:100%;margin:0;padding:0;background-color:white;border:1px solid lightgray;box-sizing:border-box;display:flex;flex-direction:column;">
          <div class="node-header" style="margin:0;background-color:#3AB6E3;height:10px;width:100%;border-radius:1px"></div>
          <div class="node-content" style="position:relative;padding:20px;padding-top:5px;text-align:center;box-sizing:border-box;flex:1;">
            <div class="node-name" style="padding-bottom:10px;color:#111672;font-size:20px;font-weight:bold">${d.data.name || ''}</div>
            <div class="node-head" style="padding-bottom:5px;color:#404040;font-size:16px;font-weight:bold;margin-top:4px">${d.data.head || ''}</div>
            <div class="node-members" style="color:#404040;font-size:14px;margin-top:0px">${(d.data.members || []).join('<br>')}</div>
          </div>
        </div>
      </div>
    `)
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
      state.selectedNode = d;
      state.chart.render();

      if (isDoubleClick) {
        onNodeDoubleClick();
        lastNodeClick = { id: null, time: 0 };
        return;
      }

      lastNodeClick = { id: nodeData.id, time: now };
    })
    .render();

  window.addEventListener('resize', () => {
    state.chart.svgWidth(getChartWidth()).svgHeight(getChartHeight()).render();
  });
}

export function clearSelectedNode() {
  state.selectedNode = null;
}

export function clearNodeHighlight() {
  clearHighlight();
}
