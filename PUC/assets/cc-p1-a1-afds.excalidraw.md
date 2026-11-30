---

excalidraw-plugin: parsed
tags: [excalidraw]

---
==⚠  Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠==


# Excalidraw Data

## Text Elements
P1 A1 — os quatro AFDs do gabarito ^te001

círculo duplo = estado final · aresta 'outro' = qualquer caractere que não tenha aresta própria ^te002

a) 0[xX][0-9a-fA-F]+ ^te003

q0 ^te005

início ^te007

q1 ^te009

q2 ^te011

q3 ^te013

0 ^te016

x | X ^te018

hex ^te020

hex ^te022

q2 NÃO é final: '0x' sozinho não é constante (é o + da ER) ^te023

b) \"([^\"\\\n]|\\.)*\" ^te024

q0 ^te026

início ^te028

q1 ^te030

q2 ^te032

q3 ^te034

" ^te037

" ^te039

comum (≠ " \ \n) ^te041

\ ^te043

qualquer ^te045

a barra 'protege' o caractere seguinte:
\" volta a q1 em vez de ir para q3 ^te046

c) [0-9]+\.[0-9]*(exp)? | \.[0-9]+(exp)?      exp = [eE][+-]?[0-9]+ ^te047

q0 ^te049

início ^te051

q1 ^te053

q2 ^te055

q4 ^te058

q5 ^te060

q6 ^te063

q7 ^te065

q8 ^te067

díg ^te070

díg ^te072

. ^te074

díg ^te076

. ^te078

díg ^te080

díg ^te082

e | E ^te084

e | E ^te086

+ | - ^te088

díg ^te090

díg ^te092

díg ^te094

q4 não é final: '.' sozinho é rejeitado
(é por isso que a ER tem duas alternativas) ^te095

d) "//".* ^te096

q0 ^te098

início ^te100

q1 ^te102

q2 ^te104

/ ^te107

/ ^te109

≠ \n ^te111

o '.' não casa \n: o AFD para no fim da linha sozinho ^te112

%%
## Drawing
```json
{
 "type": "excalidraw",
 "version": 2,
 "source": "https://github.com/zsviczian/obsidian-excalidraw-plugin",
 "elements": [
  {
   "id": "te001",
   "type": "text",
   "x": 0,
   "y": -80,
   "width": 495.04,
   "height": 35.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 602878527,
   "version": 1,
   "versionNonce": 1042032340,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "P1 A1 — os quatro AFDs do gabarito",
   "originalText": "P1 A1 — os quatro AFDs do gabarito",
   "fontSize": 28,
   "fontFamily": 1,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "te002",
   "type": "text",
   "x": 0,
   "y": -42,
   "width": 839.8000000000001,
   "height": 21.25,
   "angle": 0,
   "strokeColor": "#868e96",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 101430566,
   "version": 1,
   "versionNonce": 1920423527,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "círculo duplo = estado final · aresta 'outro' = qualquer caractere que não tenha aresta própria",
   "originalText": "círculo duplo = estado final · aresta 'outro' = qualquer caractere que não tenha aresta própria",
   "fontSize": 17,
   "fontFamily": 1,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "te003",
   "type": "text",
   "x": 0,
   "y": 0,
   "width": 240.0,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1971c2",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 791363373,
   "version": 1,
   "versionNonce": 517938975,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "a) 0[xX][0-9a-fA-F]+",
   "originalText": "a) 0[xX][0-9a-fA-F]+",
   "fontSize": 20,
   "fontFamily": 3,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "el004",
   "type": "ellipse",
   "x": 48,
   "y": 58,
   "width": 64,
   "height": 64,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ffffff",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 1484533270,
   "version": 1,
   "versionNonce": 342126168,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "te005"
    },
    {
     "type": "arrow",
     "id": "ar015"
    }
   ],
   "updated": 1764400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "te005",
   "type": "text",
   "x": 69.2,
   "y": 78.75,
   "width": 21.599999999999998,
   "height": 22.5,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 995322123,
   "version": 1,
   "versionNonce": 1156488152,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "q0",
   "originalText": "q0",
   "fontSize": 18,
   "fontFamily": 3,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "el004",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ar006",
   "type": "arrow",
   "x": 20.0,
   "y": 90.0,
   "width": 24.0,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 213293752,
   "version": 1,
   "versionNonce": 1372035199,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     24.0,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": null,
   "endBinding": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te007",
   "type": "text",
   "x": 10.0,
   "y": 60.0,
   "width": 43.68,
   "height": 17.5,
   "angle": 0,
   "strokeColor": "#868e96",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 769380873,
   "version": 1,
   "versionNonce": 1846883180,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "início",
   "originalText": "início",
   "fontSize": 14,
   "fontFamily": 1,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "el008",
   "type": "ellipse",
   "x": 228,
   "y": 58,
   "width": 64,
   "height": 64,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ffffff",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 208049664,
   "version": 1,
   "versionNonce": 91562502,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "te009"
    },
    {
     "type": "arrow",
     "id": "ar015"
    },
    {
     "type": "arrow",
     "id": "ar017"
    }
   ],
   "updated": 1764400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "te009",
   "type": "text",
   "x": 249.2,
   "y": 78.75,
   "width": 21.599999999999998,
   "height": 22.5,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1133753251,
   "version": 1,
   "versionNonce": 1334365608,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "q1",
   "originalText": "q1",
   "fontSize": 18,
   "fontFamily": 3,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "el008",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "el010",
   "type": "ellipse",
   "x": 408,
   "y": 58,
   "width": 64,
   "height": 64,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ffffff",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 1810408664,
   "version": 1,
   "versionNonce": 816614231,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "te011"
    },
    {
     "type": "arrow",
     "id": "ar017"
    },
    {
     "type": "arrow",
     "id": "ar019"
    }
   ],
   "updated": 1764400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "te011",
   "type": "text",
   "x": 429.2,
   "y": 78.75,
   "width": 21.599999999999998,
   "height": 22.5,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 775375263,
   "version": 1,
   "versionNonce": 479179777,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "q2",
   "originalText": "q2",
   "fontSize": 18,
   "fontFamily": 3,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "el010",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "el012",
   "type": "ellipse",
   "x": 588,
   "y": 58,
   "width": 64,
   "height": 64,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#b2f2bb",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 262731331,
   "version": 1,
   "versionNonce": 1402022367,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "te013"
    },
    {
     "type": "arrow",
     "id": "ar019"
    },
    {
     "type": "arrow",
     "id": "ar021"
    },
    {
     "type": "arrow",
     "id": "ar021"
    }
   ],
   "updated": 1764400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "te013",
   "type": "text",
   "x": 609.2,
   "y": 78.75,
   "width": 21.599999999999998,
   "height": 22.5,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1438011602,
   "version": 1,
   "versionNonce": 1109866404,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "q3",
   "originalText": "q3",
   "fontSize": 18,
   "fontFamily": 3,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "el012",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "el014",
   "type": "ellipse",
   "x": 594,
   "y": 64,
   "width": 52,
   "height": 52,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 792212987,
   "version": 1,
   "versionNonce": 1688687474,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "ar015",
   "type": "arrow",
   "x": 112.0,
   "y": 90.0,
   "width": 116.0,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 1342058619,
   "version": 1,
   "versionNonce": 610844816,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     58.0,
     0.0
    ],
    [
     116.0,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "el004",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "el008",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te016",
   "type": "text",
   "x": 164.8,
   "y": 96.0,
   "width": 10.4,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1200554535,
   "version": 1,
   "versionNonce": 1162234328,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "0",
   "originalText": "0",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ar017",
   "type": "arrow",
   "x": 292.0,
   "y": 90.0,
   "width": 116.0,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 794690787,
   "version": 1,
   "versionNonce": 1855038116,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     58.0,
     0.0
    ],
    [
     116.0,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "el008",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "el010",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te018",
   "type": "text",
   "x": 324.0,
   "y": 96.0,
   "width": 52.0,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 210990737,
   "version": 1,
   "versionNonce": 1470675092,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "x | X",
   "originalText": "x | X",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ar019",
   "type": "arrow",
   "x": 472.0,
   "y": 90.0,
   "width": 116.0,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 138574248,
   "version": 1,
   "versionNonce": 1801250824,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     58.0,
     0.0
    ],
    [
     116.0,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "el010",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "el012",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te020",
   "type": "text",
   "x": 514.4,
   "y": 96.0,
   "width": 31.200000000000003,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1080547889,
   "version": 1,
   "versionNonce": 1220951577,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "hex",
   "originalText": "hex",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ar021",
   "type": "arrow",
   "x": 592.0,
   "y": 64.0,
   "width": 80.0,
   "height": 55.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 1758540539,
   "version": 1,
   "versionNonce": 1706263145,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     -12.0,
     -55.0
    ],
    [
     68.0,
     -55.0
    ],
    [
     56.0,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "el012",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "el012",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te022",
   "type": "text",
   "x": 604.4,
   "y": -21.0,
   "width": 31.200000000000003,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 793958911,
   "version": 1,
   "versionNonce": 1319870518,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "hex",
   "originalText": "hex",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "te023",
   "type": "text",
   "x": 700,
   "y": 80,
   "width": 452.40000000000003,
   "height": 18.75,
   "angle": 0,
   "strokeColor": "#868e96",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1605366307,
   "version": 1,
   "versionNonce": 1706019238,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "q2 NÃO é final: '0x' sozinho não é constante (é o + da ER)",
   "originalText": "q2 NÃO é final: '0x' sozinho não é constante (é o + da ER)",
   "fontSize": 15,
   "fontFamily": 1,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "te024",
   "type": "text",
   "x": 0,
   "y": 220,
   "width": 276.0,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1971c2",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 108246666,
   "version": 1,
   "versionNonce": 1276973308,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "b) \\\"([^\\\"\\\\\\n]|\\\\.)*\\\"",
   "originalText": "b) \\\"([^\\\"\\\\\\n]|\\\\.)*\\\"",
   "fontSize": 20,
   "fontFamily": 3,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "el025",
   "type": "ellipse",
   "x": 48,
   "y": 288,
   "width": 64,
   "height": 64,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ffffff",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 1861747365,
   "version": 1,
   "versionNonce": 1835421388,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "te026"
    },
    {
     "type": "arrow",
     "id": "ar036"
    }
   ],
   "updated": 1764400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "te026",
   "type": "text",
   "x": 69.2,
   "y": 308.75,
   "width": 21.599999999999998,
   "height": 22.5,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 378427237,
   "version": 1,
   "versionNonce": 388988567,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "q0",
   "originalText": "q0",
   "fontSize": 18,
   "fontFamily": 3,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "el025",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ar027",
   "type": "arrow",
   "x": 20.0,
   "y": 320.0,
   "width": 24.0,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 1905831437,
   "version": 1,
   "versionNonce": 1527718501,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     24.0,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": null,
   "endBinding": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te028",
   "type": "text",
   "x": 10.0,
   "y": 290.0,
   "width": 43.68,
   "height": 17.5,
   "angle": 0,
   "strokeColor": "#868e96",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 423359633,
   "version": 1,
   "versionNonce": 1854392238,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "início",
   "originalText": "início",
   "fontSize": 14,
   "fontFamily": 1,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "el029",
   "type": "ellipse",
   "x": 268,
   "y": 288,
   "width": 64,
   "height": 64,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ffffff",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 1730026408,
   "version": 1,
   "versionNonce": 249361271,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "te030"
    },
    {
     "type": "arrow",
     "id": "ar036"
    },
    {
     "type": "arrow",
     "id": "ar038"
    },
    {
     "type": "arrow",
     "id": "ar040"
    },
    {
     "type": "arrow",
     "id": "ar040"
    },
    {
     "type": "arrow",
     "id": "ar042"
    },
    {
     "type": "arrow",
     "id": "ar044"
    }
   ],
   "updated": 1764400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "te030",
   "type": "text",
   "x": 289.2,
   "y": 308.75,
   "width": 21.599999999999998,
   "height": 22.5,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 845879739,
   "version": 1,
   "versionNonce": 1025397806,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "q1",
   "originalText": "q1",
   "fontSize": 18,
   "fontFamily": 3,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "el029",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "el031",
   "type": "ellipse",
   "x": 268,
   "y": 448,
   "width": 64,
   "height": 64,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ffffff",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 1720817578,
   "version": 1,
   "versionNonce": 29024577,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "te032"
    },
    {
     "type": "arrow",
     "id": "ar042"
    },
    {
     "type": "arrow",
     "id": "ar044"
    }
   ],
   "updated": 1764400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "te032",
   "type": "text",
   "x": 289.2,
   "y": 468.75,
   "width": 21.599999999999998,
   "height": 22.5,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 414747139,
   "version": 1,
   "versionNonce": 1971303133,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "q2",
   "originalText": "q2",
   "fontSize": 18,
   "fontFamily": 3,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "el031",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "el033",
   "type": "ellipse",
   "x": 508,
   "y": 288,
   "width": 64,
   "height": 64,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#b2f2bb",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 830833740,
   "version": 1,
   "versionNonce": 736139796,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "te034"
    },
    {
     "type": "arrow",
     "id": "ar038"
    }
   ],
   "updated": 1764400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "te034",
   "type": "text",
   "x": 529.2,
   "y": 308.75,
   "width": 21.599999999999998,
   "height": 22.5,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 129505153,
   "version": 1,
   "versionNonce": 1616005241,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "q3",
   "originalText": "q3",
   "fontSize": 18,
   "fontFamily": 3,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "el033",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "el035",
   "type": "ellipse",
   "x": 514,
   "y": 294,
   "width": 52,
   "height": 52,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1499539643,
   "version": 1,
   "versionNonce": 768182779,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "ar036",
   "type": "arrow",
   "x": 112.0,
   "y": 320.0,
   "width": 156.0,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 1409986404,
   "version": 1,
   "versionNonce": 1534197333,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     78.0,
     0.0
    ],
    [
     156.0,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "el025",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "el029",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te037",
   "type": "text",
   "x": 184.8,
   "y": 326.0,
   "width": 10.4,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 821456884,
   "version": 1,
   "versionNonce": 1905182531,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "\"",
   "originalText": "\"",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ar038",
   "type": "arrow",
   "x": 332.0,
   "y": 320.0,
   "width": 176.0,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 158807459,
   "version": 1,
   "versionNonce": 269803588,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     88.0,
     0.0
    ],
    [
     176.0,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "el029",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "el033",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te039",
   "type": "text",
   "x": 414.8,
   "y": 326.0,
   "width": 10.4,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 578075657,
   "version": 1,
   "versionNonce": 865468012,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "\"",
   "originalText": "\"",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ar040",
   "type": "arrow",
   "x": 272.0,
   "y": 294.0,
   "width": 80.0,
   "height": 55.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 433786502,
   "version": 1,
   "versionNonce": 223733796,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     -12.0,
     -55.0
    ],
    [
     68.0,
     -55.0
    ],
    [
     56.0,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "el029",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "el029",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te041",
   "type": "text",
   "x": 216.8,
   "y": 209.0,
   "width": 166.4,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 837750316,
   "version": 1,
   "versionNonce": 1764143368,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "comum (≠ \" \\ \\n)",
   "originalText": "comum (≠ \" \\ \\n)",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ar042",
   "type": "arrow",
   "x": 290.0,
   "y": 352.0,
   "width": 40.0,
   "height": 96.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 523953930,
   "version": 1,
   "versionNonce": 633799173,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     -40.0,
     48.0
    ],
    [
     0.0,
     96.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "el029",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "el031",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te043",
   "type": "text",
   "x": 226.8,
   "y": 388.0,
   "width": 10.4,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1978158609,
   "version": 1,
   "versionNonce": 185626700,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "\\",
   "originalText": "\\",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ar044",
   "type": "arrow",
   "x": 310.0,
   "y": 448.0,
   "width": 40.0,
   "height": 96.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 515677305,
   "version": 1,
   "versionNonce": 2141177113,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     40.0,
     -48.0
    ],
    [
     0.0,
     -96.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "el031",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "el029",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te045",
   "type": "text",
   "x": 326.4,
   "y": 388.0,
   "width": 83.2,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 582266387,
   "version": 1,
   "versionNonce": 1220649271,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "qualquer",
   "originalText": "qualquer",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "te046",
   "type": "text",
   "x": 620,
   "y": 400,
   "width": 304.2,
   "height": 37.5,
   "angle": 0,
   "strokeColor": "#868e96",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 2031681175,
   "version": 1,
   "versionNonce": 2045144850,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "a barra 'protege' o caractere seguinte:\n\\\" volta a q1 em vez de ir para q3",
   "originalText": "a barra 'protege' o caractere seguinte:\n\\\" volta a q1 em vez de ir para q3",
   "fontSize": 15,
   "fontFamily": 1,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "te047",
   "type": "text",
   "x": 0,
   "y": 580,
   "width": 804.0,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1971c2",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 282883493,
   "version": 1,
   "versionNonce": 1519444649,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "c) [0-9]+\\.[0-9]*(exp)? | \\.[0-9]+(exp)?      exp = [eE][+-]?[0-9]+",
   "originalText": "c) [0-9]+\\.[0-9]*(exp)? | \\.[0-9]+(exp)?      exp = [eE][+-]?[0-9]+",
   "fontSize": 20,
   "fontFamily": 3,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "el048",
   "type": "ellipse",
   "x": 48,
   "y": 798,
   "width": 64,
   "height": 64,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ffffff",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 475774524,
   "version": 1,
   "versionNonce": 1111880573,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "te049"
    },
    {
     "type": "arrow",
     "id": "ar069"
    },
    {
     "type": "arrow",
     "id": "ar077"
    }
   ],
   "updated": 1764400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "te049",
   "type": "text",
   "x": 69.2,
   "y": 818.75,
   "width": 21.599999999999998,
   "height": 22.5,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 513170967,
   "version": 1,
   "versionNonce": 78123175,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "q0",
   "originalText": "q0",
   "fontSize": 18,
   "fontFamily": 3,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "el048",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ar050",
   "type": "arrow",
   "x": 20.0,
   "y": 830.0,
   "width": 24.0,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 802433188,
   "version": 1,
   "versionNonce": 1504305925,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     24.0,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": null,
   "endBinding": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te051",
   "type": "text",
   "x": 10.0,
   "y": 800.0,
   "width": 43.68,
   "height": 17.5,
   "angle": 0,
   "strokeColor": "#868e96",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 275089728,
   "version": 1,
   "versionNonce": 1462753308,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "início",
   "originalText": "início",
   "fontSize": 14,
   "fontFamily": 1,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "el052",
   "type": "ellipse",
   "x": 228,
   "y": 718,
   "width": 64,
   "height": 64,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ffffff",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 417688199,
   "version": 1,
   "versionNonce": 736066293,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "te053"
    },
    {
     "type": "arrow",
     "id": "ar069"
    },
    {
     "type": "arrow",
     "id": "ar071"
    },
    {
     "type": "arrow",
     "id": "ar071"
    },
    {
     "type": "arrow",
     "id": "ar073"
    }
   ],
   "updated": 1764400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "te053",
   "type": "text",
   "x": 249.2,
   "y": 738.75,
   "width": 21.599999999999998,
   "height": 22.5,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1865730617,
   "version": 1,
   "versionNonce": 1155331981,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "q1",
   "originalText": "q1",
   "fontSize": 18,
   "fontFamily": 3,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "el052",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "el054",
   "type": "ellipse",
   "x": 428,
   "y": 718,
   "width": 64,
   "height": 64,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#b2f2bb",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 761578433,
   "version": 1,
   "versionNonce": 179817868,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "te055"
    },
    {
     "type": "arrow",
     "id": "ar073"
    },
    {
     "type": "arrow",
     "id": "ar075"
    },
    {
     "type": "arrow",
     "id": "ar075"
    },
    {
     "type": "arrow",
     "id": "ar083"
    }
   ],
   "updated": 1764400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "te055",
   "type": "text",
   "x": 449.2,
   "y": 738.75,
   "width": 21.599999999999998,
   "height": 22.5,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 328291636,
   "version": 1,
   "versionNonce": 818513685,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "q2",
   "originalText": "q2",
   "fontSize": 18,
   "fontFamily": 3,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "el054",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "el056",
   "type": "ellipse",
   "x": 434,
   "y": 724,
   "width": 52,
   "height": 52,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1513026883,
   "version": 1,
   "versionNonce": 507198286,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "el057",
   "type": "ellipse",
   "x": 228,
   "y": 898,
   "width": 64,
   "height": 64,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ffffff",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 929203370,
   "version": 1,
   "versionNonce": 1094994030,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "te058"
    },
    {
     "type": "arrow",
     "id": "ar077"
    },
    {
     "type": "arrow",
     "id": "ar079"
    }
   ],
   "updated": 1764400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "te058",
   "type": "text",
   "x": 249.2,
   "y": 918.75,
   "width": 21.599999999999998,
   "height": 22.5,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 2090084934,
   "version": 1,
   "versionNonce": 292192148,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "q4",
   "originalText": "q4",
   "fontSize": 18,
   "fontFamily": 3,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "el057",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "el059",
   "type": "ellipse",
   "x": 428,
   "y": 898,
   "width": 64,
   "height": 64,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#b2f2bb",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 775900789,
   "version": 1,
   "versionNonce": 100145769,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "te060"
    },
    {
     "type": "arrow",
     "id": "ar079"
    },
    {
     "type": "arrow",
     "id": "ar081"
    },
    {
     "type": "arrow",
     "id": "ar081"
    },
    {
     "type": "arrow",
     "id": "ar085"
    }
   ],
   "updated": 1764400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "te060",
   "type": "text",
   "x": 449.2,
   "y": 918.75,
   "width": 21.599999999999998,
   "height": 22.5,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1186980469,
   "version": 1,
   "versionNonce": 418133050,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "q5",
   "originalText": "q5",
   "fontSize": 18,
   "fontFamily": 3,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "el059",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "el061",
   "type": "ellipse",
   "x": 434,
   "y": 904,
   "width": 52,
   "height": 52,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 2018465589,
   "version": 1,
   "versionNonce": 892122104,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "el062",
   "type": "ellipse",
   "x": 628,
   "y": 808,
   "width": 64,
   "height": 64,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ffffff",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 1729856364,
   "version": 1,
   "versionNonce": 1478033000,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "te063"
    },
    {
     "type": "arrow",
     "id": "ar083"
    },
    {
     "type": "arrow",
     "id": "ar085"
    },
    {
     "type": "arrow",
     "id": "ar087"
    },
    {
     "type": "arrow",
     "id": "ar089"
    }
   ],
   "updated": 1764400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "te063",
   "type": "text",
   "x": 649.2,
   "y": 828.75,
   "width": 21.599999999999998,
   "height": 22.5,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 504850969,
   "version": 1,
   "versionNonce": 774871130,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "q6",
   "originalText": "q6",
   "fontSize": 18,
   "fontFamily": 3,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "el062",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "el064",
   "type": "ellipse",
   "x": 828,
   "y": 728,
   "width": 64,
   "height": 64,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ffffff",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 164419757,
   "version": 1,
   "versionNonce": 1020909274,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "te065"
    },
    {
     "type": "arrow",
     "id": "ar087"
    },
    {
     "type": "arrow",
     "id": "ar091"
    }
   ],
   "updated": 1764400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "te065",
   "type": "text",
   "x": 849.2,
   "y": 748.75,
   "width": 21.599999999999998,
   "height": 22.5,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1622443295,
   "version": 1,
   "versionNonce": 141615384,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "q7",
   "originalText": "q7",
   "fontSize": 18,
   "fontFamily": 3,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "el064",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "el066",
   "type": "ellipse",
   "x": 1028,
   "y": 808,
   "width": 64,
   "height": 64,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#b2f2bb",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 881261327,
   "version": 1,
   "versionNonce": 872757957,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "te067"
    },
    {
     "type": "arrow",
     "id": "ar089"
    },
    {
     "type": "arrow",
     "id": "ar091"
    },
    {
     "type": "arrow",
     "id": "ar093"
    },
    {
     "type": "arrow",
     "id": "ar093"
    }
   ],
   "updated": 1764400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "te067",
   "type": "text",
   "x": 1049.2,
   "y": 828.75,
   "width": 21.599999999999998,
   "height": 22.5,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 2104497105,
   "version": 1,
   "versionNonce": 1642528807,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "q8",
   "originalText": "q8",
   "fontSize": 18,
   "fontFamily": 3,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "el066",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "el068",
   "type": "ellipse",
   "x": 1034,
   "y": 814,
   "width": 52,
   "height": 52,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 211036179,
   "version": 1,
   "versionNonce": 1801224979,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "ar069",
   "type": "arrow",
   "x": 109.24196955584823,
   "y": 817.0035690862896,
   "width": 121.51606088830353,
   "height": 54.00713817257929,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 1994847809,
   "version": 1,
   "versionNonce": 1090303341,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     60.75803044415177,
     -27.003569086289644
    ],
    [
     121.51606088830353,
     -54.00713817257929
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "el048",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "el052",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te070",
   "type": "text",
   "x": 161.71049238896205,
   "y": 794.4486078751646,
   "width": 31.200000000000003,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1069524328,
   "version": 1,
   "versionNonce": 991017298,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "díg",
   "originalText": "díg",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ar071",
   "type": "arrow",
   "x": 232.0,
   "y": 724.0,
   "width": 80.0,
   "height": 55.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 483419681,
   "version": 1,
   "versionNonce": 1143640718,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     -12.0,
     -55.0
    ],
    [
     68.0,
     -55.0
    ],
    [
     56.0,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "el052",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "el052",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te072",
   "type": "text",
   "x": 244.4,
   "y": 639.0,
   "width": 31.200000000000003,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 280057393,
   "version": 1,
   "versionNonce": 677716648,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "díg",
   "originalText": "díg",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ar073",
   "type": "arrow",
   "x": 292.0,
   "y": 750.0,
   "width": 136.0,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 765866537,
   "version": 1,
   "versionNonce": 1369399771,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     68.0,
     0.0
    ],
    [
     136.0,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "el052",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "el054",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te074",
   "type": "text",
   "x": 354.8,
   "y": 756.0,
   "width": 10.4,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 243906478,
   "version": 1,
   "versionNonce": 128758995,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": ".",
   "originalText": ".",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ar075",
   "type": "arrow",
   "x": 432.0,
   "y": 724.0,
   "width": 80.0,
   "height": 55.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 2142152248,
   "version": 1,
   "versionNonce": 680141783,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     -12.0,
     -55.0
    ],
    [
     68.0,
     -55.0
    ],
    [
     56.0,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "el054",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "el054",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te076",
   "type": "text",
   "x": 444.4,
   "y": 639.0,
   "width": 31.200000000000003,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1202662476,
   "version": 1,
   "versionNonce": 181482825,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "díg",
   "originalText": "díg",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ar077",
   "type": "arrow",
   "x": 107.97303283588921,
   "y": 845.5405737977162,
   "width": 124.05393432822156,
   "height": 68.91885240456759,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 2090494134,
   "version": 1,
   "versionNonce": 128187206,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     62.026967164110786,
     34.459426202283794
    ],
    [
     124.05393432822156,
     68.91885240456759
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "el048",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "el057",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te078",
   "type": "text",
   "x": 156.05842723878465,
   "y": 883.7348309701877,
   "width": 10.4,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1190027963,
   "version": 1,
   "versionNonce": 17475934,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": ".",
   "originalText": ".",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ar079",
   "type": "arrow",
   "x": 292.0,
   "y": 930.0,
   "width": 136.0,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 924848184,
   "version": 1,
   "versionNonce": 1945433644,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     68.0,
     0.0
    ],
    [
     136.0,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "el057",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "el059",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te080",
   "type": "text",
   "x": 344.4,
   "y": 936.0,
   "width": 31.200000000000003,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1002100870,
   "version": 1,
   "versionNonce": 1902895338,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "díg",
   "originalText": "díg",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ar081",
   "type": "arrow",
   "x": 432.0,
   "y": 956.0,
   "width": 80.0,
   "height": 55.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 1845974837,
   "version": 1,
   "versionNonce": 600632738,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     -12.0,
     55.0
    ],
    [
     68.0,
     55.0
    ],
    [
     56.0,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "el059",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "el059",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te082",
   "type": "text",
   "x": 444.4,
   "y": 1019.0,
   "width": 31.200000000000003,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1525477430,
   "version": 1,
   "versionNonce": 1470124489,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "díg",
   "originalText": "díg",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ar083",
   "type": "arrow",
   "x": 489.1814881656034,
   "y": 763.1316696745215,
   "width": 141.63702366879323,
   "height": 63.73666065095699,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 1112520140,
   "version": 1,
   "versionNonce": 39079755,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     70.81851183439659,
     31.868330325478496
    ],
    [
     141.63702366879323,
     63.73666065095699
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "el054",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "el062",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te084",
   "type": "text",
   "x": 526.6134358080816,
   "y": 799.4145870931519,
   "width": 52.0,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1631584134,
   "version": 1,
   "versionNonce": 460481101,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "e | E",
   "originalText": "e | E",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ar085",
   "type": "arrow",
   "x": 489.1814881656034,
   "y": 916.8683303254785,
   "width": 141.63702366879323,
   "height": 63.73666065095699,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 753692768,
   "version": 1,
   "versionNonce": 1555075102,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     70.81851183439659,
     -31.868330325478496
    ],
    [
     141.63702366879323,
     -63.73666065095699
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "el059",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "el062",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te086",
   "type": "text",
   "x": 541.3865641919184,
   "y": 889.4145870931519,
   "width": 52.0,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1197685038,
   "version": 1,
   "versionNonce": 1129972877,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "e | E",
   "originalText": "e | E",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ar087",
   "type": "arrow",
   "x": 689.7112541083283,
   "y": 828.1154983566687,
   "width": 140.57749178334348,
   "height": 56.23099671333739,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 808946391,
   "version": 1,
   "versionNonce": 1113465018,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     70.28874589167174,
     -28.115498356668695
    ],
    [
     140.57749178334348,
     -56.23099671333739
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "el062",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "el064",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te088",
   "type": "text",
   "x": 740.6850321743739,
   "y": 804.7125804359347,
   "width": 52.0,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1193000707,
   "version": 1,
   "versionNonce": 683449408,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "+ | -",
   "originalText": "+ | -",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ar089",
   "type": "arrow",
   "x": 692.0,
   "y": 840.0,
   "width": 336.0,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 1494242664,
   "version": 1,
   "versionNonce": 2129361102,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     168.0,
     0.0
    ],
    [
     336.0,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "el062",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "el066",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te090",
   "type": "text",
   "x": 844.4,
   "y": 846.0,
   "width": 31.200000000000003,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 2146956548,
   "version": 1,
   "versionNonce": 583201102,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "díg",
   "originalText": "díg",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ar091",
   "type": "arrow",
   "x": 889.7112541083283,
   "y": 771.8845016433313,
   "width": 140.57749178334336,
   "height": 56.23099671333739,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 818182292,
   "version": 1,
   "versionNonce": 2143746297,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     70.28874589167174,
     28.115498356668695
    ],
    [
     140.57749178334336,
     56.23099671333739
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "el064",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "el066",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te092",
   "type": "text",
   "x": 937.7149678256261,
   "y": 804.7125804359347,
   "width": 31.200000000000003,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1742571818,
   "version": 1,
   "versionNonce": 1474391050,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "díg",
   "originalText": "díg",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ar093",
   "type": "arrow",
   "x": 1032.0,
   "y": 814.0,
   "width": 80.0,
   "height": 55.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 333291306,
   "version": 1,
   "versionNonce": 1661016637,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     -12.0,
     -55.0
    ],
    [
     68.0,
     -55.0
    ],
    [
     56.0,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "el066",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "el066",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te094",
   "type": "text",
   "x": 1044.4,
   "y": 729.0,
   "width": 31.200000000000003,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 837464059,
   "version": 1,
   "versionNonce": 694706204,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "díg",
   "originalText": "díg",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "te095",
   "type": "text",
   "x": 700,
   "y": 950,
   "width": 335.40000000000003,
   "height": 37.5,
   "angle": 0,
   "strokeColor": "#868e96",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 368012256,
   "version": 1,
   "versionNonce": 217360189,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "q4 não é final: '.' sozinho é rejeitado\n(é por isso que a ER tem duas alternativas)",
   "originalText": "q4 não é final: '.' sozinho é rejeitado\n(é por isso que a ER tem duas alternativas)",
   "fontSize": 15,
   "fontFamily": 1,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "te096",
   "type": "text",
   "x": 0,
   "y": 1060,
   "width": 108.0,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1971c2",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1630822737,
   "version": 1,
   "versionNonce": 1452830443,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "d) \"//\".*",
   "originalText": "d) \"//\".*",
   "fontSize": 20,
   "fontFamily": 3,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "el097",
   "type": "ellipse",
   "x": 48,
   "y": 1138,
   "width": 64,
   "height": 64,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ffffff",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 1013379468,
   "version": 1,
   "versionNonce": 233305415,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "te098"
    },
    {
     "type": "arrow",
     "id": "ar106"
    }
   ],
   "updated": 1764400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "te098",
   "type": "text",
   "x": 69.2,
   "y": 1158.75,
   "width": 21.599999999999998,
   "height": 22.5,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 656556917,
   "version": 1,
   "versionNonce": 845493955,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "q0",
   "originalText": "q0",
   "fontSize": 18,
   "fontFamily": 3,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "el097",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ar099",
   "type": "arrow",
   "x": 20.0,
   "y": 1170.0,
   "width": 24.0,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 1554831160,
   "version": 1,
   "versionNonce": 2646292,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     24.0,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": null,
   "endBinding": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te100",
   "type": "text",
   "x": 10.0,
   "y": 1140.0,
   "width": 43.68,
   "height": 17.5,
   "angle": 0,
   "strokeColor": "#868e96",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1378860879,
   "version": 1,
   "versionNonce": 93743912,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "início",
   "originalText": "início",
   "fontSize": 14,
   "fontFamily": 1,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "el101",
   "type": "ellipse",
   "x": 228,
   "y": 1138,
   "width": 64,
   "height": 64,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ffffff",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 487096736,
   "version": 1,
   "versionNonce": 220975603,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "te102"
    },
    {
     "type": "arrow",
     "id": "ar106"
    },
    {
     "type": "arrow",
     "id": "ar108"
    }
   ],
   "updated": 1764400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "te102",
   "type": "text",
   "x": 249.2,
   "y": 1158.75,
   "width": 21.599999999999998,
   "height": 22.5,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 279719847,
   "version": 1,
   "versionNonce": 423375237,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "q1",
   "originalText": "q1",
   "fontSize": 18,
   "fontFamily": 3,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "el101",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "el103",
   "type": "ellipse",
   "x": 408,
   "y": 1138,
   "width": 64,
   "height": 64,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#b2f2bb",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 286083278,
   "version": 1,
   "versionNonce": 766065837,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "te104"
    },
    {
     "type": "arrow",
     "id": "ar108"
    },
    {
     "type": "arrow",
     "id": "ar110"
    },
    {
     "type": "arrow",
     "id": "ar110"
    }
   ],
   "updated": 1764400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "te104",
   "type": "text",
   "x": 429.2,
   "y": 1158.75,
   "width": 21.599999999999998,
   "height": 22.5,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1106676102,
   "version": 1,
   "versionNonce": 1301969758,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "q2",
   "originalText": "q2",
   "fontSize": 18,
   "fontFamily": 3,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "el103",
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "el105",
   "type": "ellipse",
   "x": 414,
   "y": 1144,
   "width": 52,
   "height": 52,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1342641325,
   "version": 1,
   "versionNonce": 1769416303,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false
  },
  {
   "id": "ar106",
   "type": "arrow",
   "x": 112.0,
   "y": 1170.0,
   "width": 116.0,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 1427620954,
   "version": 1,
   "versionNonce": 1383917257,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     58.0,
     0.0
    ],
    [
     116.0,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "el097",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "el101",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te107",
   "type": "text",
   "x": 164.8,
   "y": 1176.0,
   "width": 10.4,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 224398417,
   "version": 1,
   "versionNonce": 1006390899,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "/",
   "originalText": "/",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ar108",
   "type": "arrow",
   "x": 292.0,
   "y": 1170.0,
   "width": 116.0,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 1380135313,
   "version": 1,
   "versionNonce": 1208488579,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     58.0,
     0.0
    ],
    [
     116.0,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "el101",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "el103",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te109",
   "type": "text",
   "x": 344.8,
   "y": 1176.0,
   "width": 10.4,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 14616396,
   "version": 1,
   "versionNonce": 1024254514,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "/",
   "originalText": "/",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "ar110",
   "type": "arrow",
   "x": 412.0,
   "y": 1144.0,
   "width": 80.0,
   "height": 55.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 1041423619,
   "version": 1,
   "versionNonce": 246409150,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "points": [
    [
     0.0,
     0.0
    ],
    [
     -12.0,
     -55.0
    ],
    [
     68.0,
     -55.0
    ],
    [
     56.0,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "el103",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "el103",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "te111",
   "type": "text",
   "x": 419.2,
   "y": 1059.0,
   "width": 41.6,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 506415679,
   "version": 1,
   "versionNonce": 1351293440,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "≠ \\n",
   "originalText": "≠ \\n",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  },
  {
   "id": "te112",
   "type": "text",
   "x": 520,
   "y": 1160,
   "width": 413.40000000000003,
   "height": 18.75,
   "angle": 0,
   "strokeColor": "#868e96",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1281379016,
   "version": 1,
   "versionNonce": 102546949,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1764400000000,
   "link": null,
   "locked": false,
   "text": "o '.' não casa \\n: o AFD para no fim da linha sozinho",
   "originalText": "o '.' não casa \\n: o AFD para no fim da linha sozinho",
   "fontSize": 15,
   "fontFamily": 1,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "autoResize": true
  }
 ],
 "appState": {
  "gridSize": null,
  "viewBackgroundColor": "#ffffff"
 },
 "files": {}
}
```
%%