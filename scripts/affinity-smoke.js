'use strict';
// Affinity SDK 3.3.x, CommonJS in the in-app Script Editor only.
// Run once on a NEW, blank, 256x256 px RGB scratch document with no selection.
// This intentionally does not create/open/save files or alter settings.
// API pattern: official Affinity crop marks tutorial; verify against your version.
const { BlendMode } = require('affinity:common');
const { SVG11 } = require('/colours.js');
const { AddChildNodesCommandBuilder, CompoundCommandBuilder } = require('/commands.js');
const { Document } = require('/document.js');
const { FillDescriptor } = require('/fills.js');
const { Curve, PolyCurve, Rectangle } = require('/geometry.js');
const { LineStyleDescriptor } = require('/linestyle.js');
const { ContainerNodeDefinition, PolyCurveNodeDefinition } = require('/nodes.js');

function main() {
  const doc = Document.current;
  if (!doc) throw new Error('Open a disposable blank 256x256 document first.');
  if (doc.selection.nodes.toArray().length) throw new Error('Deselect objects in the disposable document.');
  const none = FillDescriptor.createNone();
  const ink = FillDescriptor.createSolid(SVG11.black, BlendMode.Normal);
  const fill = FillDescriptor.createSolid(SVG11.teal, BlendMode.Normal);
  const stroke = LineStyleDescriptor.createDefault(3);
  function node(curve, inside, name) {
    const geometry = PolyCurve.create();
    geometry.addCurve(curve);
    const definition = PolyCurveNodeDefinition.create(geometry, inside, ink, stroke, none);
    definition.userDescription = name;
    return definition;
  }
  const layer = AddChildNodesCommandBuilder.create();
  layer.addNode(ContainerNodeDefinition.create('Scratch: editable construction'));
  const art = AddChildNodesCommandBuilder.create();
  art.addNode(node(Curve.createEllipse(new Rectangle(40, 40, 176, 120)), fill, 'Mass / ellipse'));
  art.addNode(node(Curve.createLineXY(48, 196, 208, 196), none, 'Axis / baseline'));
  const command = CompoundCommandBuilder.create()
    .addCommand(layer.createCommand(true))
    .addCommand(art.createCommand(false)).createCommand();
  doc.executeCommand(command);
}
main();
