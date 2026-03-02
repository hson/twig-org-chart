export function renderNodeContent(node, width, height) {
  return `
    <div class="node-outer" style="width:${width}px;height:${height}px;margin:0;padding:0;box-sizing:border-box;">
      <div class="node-inner" style="width:100%;height:100%;margin:0;padding:0;background-color:white;border:1px solid lightgray;box-sizing:border-box;display:flex;flex-direction:column;">
        <div class="node-header" style="margin:0;background-color:#3AB6E3;height:10px;width:100%;border-radius:1px"></div>
        <div class="node-content" style="position:relative;padding:20px;padding-top:5px;text-align:center;box-sizing:border-box;flex:1;">
          <div class="node-name" style="padding-bottom:10px;color:#111672;font-size:20px;font-weight:bold">${node.name || ''}</div>
          <div class="node-head" style="padding-bottom:5px;color:#404040;font-size:16px;font-weight:bold;margin-top:4px">${node.head || ''}</div>
          <div class="node-members" style="color:#404040;font-size:14px;margin-top:0px">${(node.members || []).join('<br>')}</div>
        </div>
      </div>
    </div>
  `;
}
