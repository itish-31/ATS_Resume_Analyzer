from pyvis.network import Network

def create_mindmap(data):
    net = Network(height="600px",
                  width="100%",
                  bgcolor="#0e1117",
                  font_color="white",
                  notebook=False
                  )

    center = "Resume Analysis"
    net.add_node(center, size=30)

    for key, values in data.items():
        net.add_node(key)
        net.add_edge(center, key)

        for v in values:
            net.add_node(v)
            net.add_edge(key, v)

    net.write_html("mindmap.html")