import CytoscapeComponent
  from "react-cytoscapejs";


function NetworkGraph({
  graph
}) {

  if (!graph) {

    return (
      <p>
        Upload a statement
        to generate the network.
      </p>
    );

  }


  const elements = [

    ...graph.nodes,

    ...graph.edges

  ];


  const stylesheet = [

    {
      selector: "node",

      style: {

        label:
          "data(label)",

        width: 48,

        height: 48,

        "font-size": 11,

        "text-valign":
          "center",

        "text-halign":
          "center",

        "background-color":
          "#2563eb",

        color:
          "#ffffff"

      }

    },


    {

      selector:
        'node[risk >= 81]',

      style: {

        "background-color":
          "#dc2626",

        width: 65,

        height: 65

      }

    },


    {

      selector:
        'node[risk >= 61][risk < 81]',

      style: {

        "background-color":
          "#f97316"

      }

    },


    {

      selector:
        'node[risk >= 31][risk < 61]',

      style: {

        "background-color":
          "#eab308"

      }

    },


    {

      selector: "edge",

      style: {

        width: 2,

        "line-color":
          "#64748b",

        "target-arrow-color":
          "#64748b",

        "target-arrow-shape":
          "triangle",

        "curve-style":
          "bezier"

      }

    }

  ];


  return (

    <div className="graph">

      <CytoscapeComponent

        elements={elements}

        stylesheet={stylesheet}

        layout={{
          name: "cose",
          animate: true,
          padding: 30
        }}

        style={{
          width: "100%",
          height: "600px"
        }}

      />

    </div>

  );

}


export default NetworkGraph;