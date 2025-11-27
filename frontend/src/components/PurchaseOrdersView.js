import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './PurchaseOrdersView.css';

interface PurchaseOrder {
    id: number;
    title: string;
    date: string;
    status: string;
}

const PurchaseOrdersView: React.FC = () => {
    const [purchaseOrders, setPurchaseOrders] = useState<PurchaseOrder[]>([]);
    const [loading, setLoading] = useState<boolean>(true);
    const [error, setError] = useState<string | null>(null);
    const [searchTerm, setSearchTerm] = useState<string>('');
    const [currentPage, setCurrentPage] = useState<number>(1);
    const [itemsPerPage] = useState<number>(10);

    useEffect(() => {
        const fetchPurchaseOrders = async () => {
            try {
                const response = await axios.get('/api/purchase-orders');
                setPurchaseOrders(response.data);
            } catch (err) {
                setError('Failed to load purchase orders');
            } finally {
                setLoading(false);
            }
        };
        fetchPurchaseOrders();
    }, []);

    const handleSearchChange = (event: React.ChangeEvent<HTMLInputElement>) => {
        setSearchTerm(event.target.value);
    };

    const filteredOrders = purchaseOrders.filter(order =>
        order.title.toLowerCase().includes(searchTerm.toLowerCase())
    );

    const indexOfLastOrder = currentPage * itemsPerPage;
    const indexOfFirstOrder = indexOfLastOrder - itemsPerPage;
    const currentOrders = filteredOrders.slice(indexOfFirstOrder, indexOfLastOrder);

    const paginate = (pageNumber: number) => setCurrentPage(pageNumber);

    return (
        <div className="purchase-orders-view">
            <h1>Purchase Orders</h1>
            <button onClick={() => {/* Logic to create a new purchase order */}}>Create New Order</button>
            {error && <div className="notification error">{error}</div>}
            <input
                type="text"
                placeholder="Search..."
                value={searchTerm}
                onChange={handleSearchChange}
            />
            {loading ? (
                <div>Loading...</div>
            ) : currentOrders.length > 0 ? (
                <ul>
                    {currentOrders.map(order => (
                        <li key={order.id}>
                            <h2>{order.title}</h2>
                            <p>Date: {order.date}</p>
                            <p>Status: {order.status}</p>
                        </li>
                    ))}
                </ul>
            ) : (
                <div>No purchase orders found.</div>
            )}
            <div className="pagination">
                {Array.from({ length: Math.ceil(filteredOrders.length / itemsPerPage) }, (_, index) => (
                    <button key={index + 1} onClick={() => paginate(index + 1)}>
                        {index + 1}
                    </button>
                ))}
            </div>
        </div>
    );
};

export default PurchaseOrdersView;