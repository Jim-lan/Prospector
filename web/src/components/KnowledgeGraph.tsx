"use client";

import { useCallback, useEffect, useState } from 'react';
import ReactFlow, {
    Node,
    Edge,
    Controls,
    Background,
    useNodesState,
    useEdgesState,
    MarkerType
} from 'reactflow';
import 'reactflow/dist/style.css';
import useSWR from 'swr';

const fetcher = (url: string) => fetch(url).then((res) => res.json());

const nodeTypes = {
    // We can add custom node types here later
};

export default function KnowledgeGraph() {
    const { data, error, mutate } = useSWR('http://localhost:8000/api/knowledge/graph', fetcher, {
        refreshInterval: 5000 // Poll every 5s for updates
    });

    const [nodes, setNodes, onNodesChange] = useNodesState([]);
    const [edges, setEdges, onEdgesChange] = useEdgesState([]);

    useEffect(() => {
        if (data) {
            // Transform backend data to React Flow format if needed
            // Current backend returns {nodes: [], edges: []} matching React Flow structure
            setNodes(data.nodes || []);
            setEdges(data.edges || []);
        }
    }, [data, setNodes, setEdges]);

    if (error) return <div className="text-red-500">Failed to load graph</div>;
    if (!data) return <div className="text-gold animate-pulse">Scanning Knowledge Base...</div>;

    return (
        <div className="w-full h-full bg-slate-900 border border-white/10 rounded-xl overflow-hidden shadow-2xl">
            <ReactFlow
                nodes={nodes}
                edges={edges}
                onNodesChange={onNodesChange}
                onEdgesChange={onEdgesChange}
                nodeTypes={nodeTypes}
                fitView
            >
                <Background gap={20} size={1} color="#333" />
                <Controls className="bg-white/10 border border-white/10 text-white fill-white" />
            </ReactFlow>
        </div>
    );
}
