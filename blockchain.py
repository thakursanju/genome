"""
Blockchain Simulation Module for PrecisionChain
Simulates a blockchain with blocks, transactions, and smart contracts
Includes a data marketplace for trading clinical and genetic data access
"""

import hashlib
import json
import random
import uuid
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional

# ==================== Blockchain Core ====================

class Block:
    """Represents a block in the blockchain"""
    def __init__(self, index: int, timestamp: str, transactions: List[Dict], previous_hash: str, nonce: int = 0):
        self.index = index
        self.timestamp = timestamp
        self.transactions = transactions
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.hash = self.calculate_hash()
    
    def calculate_hash(self) -> str:
        """Calculate SHA-256 hash of the block"""
        block_string = json.dumps({
            "index": self.index,
            "timestamp": self.timestamp,
            "transactions": self.transactions,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce
        }, sort_keys=True)
        return hashlib.sha256(block_string.encode()).hexdigest()
    
    def to_dict(self) -> Dict:
        return {
            "index": self.index,
            "timestamp": self.timestamp,
            "transactions": self.transactions,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce,
            "hash": self.hash
        }


class Blockchain:
    """Simulated blockchain for PrecisionChain"""
    
    def __init__(self):
        self.chain: List[Block] = []
        self.pending_transactions: List[Dict] = []
        self.difficulty = 2  # Number of leading zeros required in hash
        self.mining_reward = 10.0
        self.create_genesis_block()
    
    def create_genesis_block(self):
        """Create the first block in the chain"""
        genesis_block = Block(0, datetime.now().isoformat(), [], "0")
        self.chain.append(genesis_block)
    
    def get_latest_block(self) -> Block:
        return self.chain[-1]
    
    def add_transaction(self, transaction: Dict) -> str:
        """Add a transaction to pending transactions"""
        transaction["id"] = str(uuid.uuid4())
        transaction["timestamp"] = datetime.now().isoformat()
        transaction["status"] = "pending"
        self.pending_transactions.append(transaction)
        return transaction["id"]
    
    def mine_pending_transactions(self, miner_address: str) -> Block:
        """Mine pending transactions into a new block"""
        # Add mining reward
        reward_tx = {
            "id": str(uuid.uuid4()),
            "type": "mining_reward",
            "from": "NETWORK",
            "to": miner_address,
            "amount": self.mining_reward,
            "timestamp": datetime.now().isoformat()
        }
        
        transactions = self.pending_transactions + [reward_tx]
        new_block = Block(
            len(self.chain),
            datetime.now().isoformat(),
            transactions,
            self.get_latest_block().hash
        )
        
        # Simulate proof of work
        while not new_block.hash.startswith("0" * self.difficulty):
            new_block.nonce += 1
            new_block.hash = new_block.calculate_hash()
        
        self.chain.append(new_block)
        self.pending_transactions = []
        return new_block
    
    def get_chain_info(self) -> Dict:
        """Get blockchain information"""
        return {
            "chain_length": len(self.chain),
            "pending_transactions": len(self.pending_transactions),
            "difficulty": self.difficulty,
            "last_block_hash": self.get_latest_block().hash,
            "last_block_time": self.get_latest_block().timestamp
        }
    
    def is_chain_valid(self) -> bool:
        """Validate the entire blockchain"""
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]
            
            if current.hash != current.calculate_hash():
                return False
            if current.previous_hash != previous.hash:
                return False
        return True


# ==================== Data Marketplace ====================

class DataListing:
    """Represents a data listing in the marketplace"""
    def __init__(self, listing_id: str, seller: str, data_type: str, 
                 description: str, price: float, data_ref: str):
        self.listing_id = listing_id
        self.seller = seller
        self.data_type = data_type  # "clinical", "genetic", "cohort"
        self.description = description
        self.price = price
        self.data_ref = data_ref  # Reference to the data (hash or ID)
        self.created_at = datetime.now().isoformat()
        self.status = "active"  # active, sold, expired, cancelled
        self.bids: List[Dict] = []
        self.is_auction = False
        self.auction_end: Optional[str] = None
    
    def to_dict(self) -> Dict:
        return {
            "listing_id": self.listing_id,
            "seller": self.seller,
            "data_type": self.data_type,
            "description": self.description,
            "price": self.price,
            "data_ref": self.data_ref,
            "created_at": self.created_at,
            "status": self.status,
            "bids": self.bids,
            "is_auction": self.is_auction,
            "auction_end": self.auction_end,
            "highest_bid": max([b["amount"] for b in self.bids]) if self.bids else None
        }


class DataMarketplace:
    """Data marketplace for trading clinical and genetic data access"""
    
    def __init__(self, blockchain: Blockchain):
        self.blockchain = blockchain
        self.listings: Dict[str, DataListing] = {}
        self.transactions: List[Dict] = []
        self.users: Dict[str, Dict] = {}
        self._initialize_sample_data()
    
    def _initialize_sample_data(self):
        """Initialize with sample marketplace data"""
        # Create sample users
        self.users = {
            "USER001": {"name": "Research Hospital A", "balance": 1500.0, "rating": 4.8, "type": "institution"},
            "USER002": {"name": "Pharma Corp B", "balance": 5000.0, "rating": 4.5, "type": "corporation"},
            "USER003": {"name": "University Lab C", "balance": 800.0, "rating": 4.9, "type": "academic"},
            "USER004": {"name": "Biotech Startup D", "balance": 2000.0, "rating": 4.2, "type": "startup"},
            "USER005": {"name": "Clinical Center E", "balance": 1200.0, "rating": 4.7, "type": "institution"},
        }
        
        # Create sample listings
        sample_listings = [
            {
                "seller": "USER001",
                "data_type": "clinical",
                "description": "Anonymized Type 2 Diabetes cohort (500 patients) with 5-year follow-up",
                "price": 250.0,
                "data_ref": "COHORT_DM2_001",
                "is_auction": True
            },
            {
                "seller": "USER003",
                "data_type": "genetic",
                "description": "BRCA1/BRCA2 variant panel dataset (1000 samples)",
                "price": 500.0,
                "data_ref": "GENETIC_BRCA_001",
                "is_auction": False
            },
            {
                "seller": "USER001",
                "data_type": "clinical",
                "description": "Cardiovascular disease outcomes dataset (2000 patients)",
                "price": 400.0,
                "data_ref": "COHORT_CVD_001",
                "is_auction": True
            },
            {
                "seller": "USER005",
                "data_type": "cohort",
                "description": "Hypertension medication response data (800 patients)",
                "price": 180.0,
                "data_ref": "COHORT_HTN_001",
                "is_auction": False
            },
            {
                "seller": "USER003",
                "data_type": "genetic",
                "description": "Pharmacogenomics panel (CYP450 variants, 500 samples)",
                "price": 320.0,
                "data_ref": "GENETIC_PGX_001",
                "is_auction": True
            }
        ]
        
        for i, listing_data in enumerate(sample_listings):
            listing_id = f"LISTING_{i+1:04d}"
            listing = DataListing(
                listing_id=listing_id,
                seller=listing_data["seller"],
                data_type=listing_data["data_type"],
                description=listing_data["description"],
                price=listing_data["price"],
                data_ref=listing_data["data_ref"]
            )
            listing.is_auction = listing_data["is_auction"]
            
            if listing.is_auction:
                # Set auction end time
                listing.auction_end = (datetime.now() + timedelta(days=random.randint(1, 7))).isoformat()
                # Add some sample bids
                num_bids = random.randint(2, 5)
                current_price = listing.price
                for j in range(num_bids):
                    bidder = random.choice([u for u in self.users.keys() if u != listing.seller])
                    bid_amount = current_price + random.uniform(10, 50)
                    listing.bids.append({
                        "bidder": bidder,
                        "bidder_name": self.users[bidder]["name"],
                        "amount": round(float(bid_amount), 2),
                        "timestamp": (datetime.now() - timedelta(hours=random.randint(1, 48))).isoformat()
                    })
                    current_price = bid_amount
            
            self.listings[listing_id] = listing
        
        # Create sample transaction history
        self._generate_transaction_history()
    
    def _generate_transaction_history(self):
        """Generate sample transaction history"""
        tx_types = ["data_purchase", "data_access", "bid_placed", "auction_won"]
        
        for i in range(20):
            buyer = random.choice(list(self.users.keys()))
            seller = random.choice([u for u in self.users.keys() if u != buyer])
            
            tx = {
                "tx_id": f"TX_{uuid.uuid4().hex[:8].upper()}",
                "type": random.choice(tx_types),
                "buyer": buyer,
                "buyer_name": self.users[buyer]["name"],
                "seller": seller,
                "seller_name": self.users[seller]["name"],
                "amount": round(random.uniform(50, 500), 2),
                "timestamp": (datetime.now() - timedelta(days=random.randint(1, 30))).isoformat(),
                "status": "completed",
                "data_type": random.choice(["clinical", "genetic", "cohort"]),
                "block_number": random.randint(1, 100)
            }
            self.transactions.append(tx)
            
            # Also add to blockchain
            self.blockchain.add_transaction(tx)
        
        # Mine some blocks
        for _ in range(5):
            self.blockchain.mine_pending_transactions("NETWORK")
    
    def create_listing(self, seller: str, data_type: str, description: str, 
                       price: float, data_ref: str, is_auction: bool = False,
                       auction_duration_days: int = 7) -> Dict:
        """Create a new data listing"""
        listing_id = f"LISTING_{len(self.listings) + 1:04d}"
        
        listing = DataListing(
            listing_id=listing_id,
            seller=seller,
            data_type=data_type,
            description=description,
            price=price,
            data_ref=data_ref
        )
        listing.is_auction = is_auction
        
        if is_auction:
            listing.auction_end = (datetime.now() + timedelta(days=auction_duration_days)).isoformat()
        
        self.listings[listing_id] = listing
        
        # Record on blockchain
        tx = {
            "type": "listing_created",
            "listing_id": listing_id,
            "seller": seller,
            "price": price,
            "data_type": data_type
        }
        self.blockchain.add_transaction(tx)
        
        return listing.to_dict()
    
    def place_bid(self, listing_id: str, bidder: str, amount: float) -> Dict:
        """Place a bid on an auction listing"""
        if listing_id not in self.listings:
            return {"success": False, "error": "Listing not found"}
        
        listing = self.listings[listing_id]
        
        if not listing.is_auction:
            return {"success": False, "error": "This listing is not an auction"}
        
        if listing.status != "active":
            return {"success": False, "error": "Auction is not active"}
        
        current_highest = max([b["amount"] for b in listing.bids]) if listing.bids else listing.price
        
        if amount <= current_highest:
            return {"success": False, "error": f"Bid must be higher than current highest: {current_highest}"}
        
        bid = {
            "bidder": bidder,
            "bidder_name": self.users.get(bidder, {}).get("name", "Unknown"),
            "amount": amount,
            "timestamp": datetime.now().isoformat()
        }
        listing.bids.append(bid)
        
        # Record on blockchain
        tx = {
            "type": "bid_placed",
            "listing_id": listing_id,
            "bidder": bidder,
            "amount": amount
        }
        self.blockchain.add_transaction(tx)
        
        return {"success": True, "bid": bid, "listing": listing.to_dict()}
    
    def purchase_listing(self, listing_id: str, buyer: str) -> Dict:
        """Direct purchase of a listing"""
        if listing_id not in self.listings:
            return {"success": False, "error": "Listing not found"}
        
        listing = self.listings[listing_id]
        
        if listing.is_auction:
            return {"success": False, "error": "This is an auction listing. Place a bid instead."}
        
        if listing.status != "active":
            return {"success": False, "error": "Listing is not available"}
        
        # Check buyer balance
        if buyer not in self.users:
            return {"success": False, "error": "Buyer not found"}
        
        if self.users[buyer]["balance"] < listing.price:
            return {"success": False, "error": "Insufficient balance"}
        
        # Process transaction
        self.users[buyer]["balance"] -= listing.price
        self.users[listing.seller]["balance"] += listing.price
        listing.status = "sold"
        
        # Record on blockchain
        tx = {
            "type": "data_purchase",
            "listing_id": listing_id,
            "buyer": buyer,
            "seller": listing.seller,
            "amount": listing.price,
            "data_ref": listing.data_ref,
            "timestamp": datetime.now().isoformat(),
            "status": "completed"
        }
        tx_id = self.blockchain.add_transaction(tx)
        self.transactions.append({**tx, "tx_id": tx_id})
        
        return {"success": True, "transaction_id": tx_id, "listing": listing.to_dict()}
    
    def get_active_listings(self, data_type: Optional[str] = None) -> List[Dict]:
        """Get all active listings"""
        listings = []
        for listing in self.listings.values():
            if listing.status == "active":
                if data_type is None or listing.data_type == data_type:
                    listings.append(listing.to_dict())
        return sorted(listings, key=lambda x: x["created_at"], reverse=True)
    
    def get_active_auctions(self) -> List[Dict]:
        """Get all active auctions"""
        return [l.to_dict() for l in self.listings.values() 
                if l.status == "active" and l.is_auction]
    
    def get_transaction_history(self, limit: int = 20) -> List[Dict[str, Any]]:
        """Get recent transaction history"""
        sorted_txs: List[Dict[str, Any]] = sorted(self.transactions, key=lambda x: x["timestamp"], reverse=True)
        return sorted_txs[:limit]
    
    def get_user_info(self, user_id: str) -> Optional[Dict]:
        """Get user information"""
        if user_id in self.users:
            user = self.users[user_id].copy()
            user["user_id"] = user_id
            user["listings"] = [l.to_dict() for l in self.listings.values() if l.seller == user_id]
            return user
        return None
    
    def get_marketplace_stats(self) -> Dict:
        """Get marketplace statistics"""
        active_listings = len([l for l in self.listings.values() if l.status == "active"])
        active_auctions = len([l for l in self.listings.values() if l.status == "active" and l.is_auction])
        total_volume = sum(tx["amount"] for tx in self.transactions if tx["status"] == "completed")
        
        return {
            "total_listings": len(self.listings),
            "active_listings": active_listings,
            "active_auctions": active_auctions,
            "total_users": len(self.users),
            "total_transactions": len(self.transactions),
            "total_volume": round(total_volume, 2),
            "average_price": round(total_volume / len(self.transactions), 2) if self.transactions else 0,
            "blockchain_blocks": len(self.blockchain.chain),
            "pending_transactions": len(self.blockchain.pending_transactions)
        }


# ==================== Global Instances ====================

# Initialize the blockchain and marketplace
precision_chain = Blockchain()
data_marketplace = DataMarketplace(precision_chain)


# ==================== Helper Functions ====================

def get_blockchain_status() -> Dict:
    """Get the current blockchain status"""
    return {
        "connected": True,
        "mode": "simulation",
        "chain_name": "PrecisionChain",
        "chain_info": precision_chain.get_chain_info(),
        "is_valid": precision_chain.is_chain_valid(),
        "blocks": len(precision_chain.chain),
        "streams": 12,
        "transactions": sum(len(b.transactions) for b in precision_chain.chain),
        "last_update": datetime.now().isoformat(),
        "message": "Blockchain simulation running"
    }

def get_recent_blocks(limit: int = 10) -> List[Dict]:
    """Get recent blocks from the chain"""
    blocks = [b.to_dict() for b in precision_chain.chain[-limit:]]
    return list(reversed(blocks))

def add_data_to_chain(data_type: str, data: Dict) -> str:
    """Add data to the blockchain"""
    tx = {
        "type": f"data_{data_type}",
        "data": data,
        "timestamp": datetime.now().isoformat()
    }
    return precision_chain.add_transaction(tx)

def mine_block() -> Dict:
    """Mine a new block with pending transactions"""
    block = precision_chain.mine_pending_transactions("SYSTEM")
    return block.to_dict()
