# Nexus Chronicles Knowledge Base

## Description

This knowledge base contains information about the **Nexus Chronicles** universe - a fictional science fiction setting created for RAG (Retrieval-Augmented Generation) testing purposes.

### Source Universe

The content is based on the **Marvel Cinematic Universe (MCU)**, but all key terms have been systematically replaced with fictional equivalents to ensure that Large Language Models cannot answer questions from memory.

## Purpose

This knowledge base was created to:
1. Test RAG systems with content unknown to pre-trained LLMs
2. Verify that the system genuinely retrieves information from the knowledge base
3. Prevent LLMs from answering questions based on training data rather than retrieved context

## Statistics

- **Total Documents**: 32
- **Categories**: Heroes, Villains, Organizations, Locations, Objects, Concepts, Races, Powers
- **Term Replacements**: 116 key terms mapped to fictional equivalents

## Universe Overview

### The Nexus Chronicles

The Nexus Chronicles follows the stories of extraordinary individuals with superhuman abilities who protect **Terra Prime** (Earth) and the broader cosmos from existential threats.

#### Key Organizations

- **Vanguard Coalition**: Terra Prime's mightiest heroes
- **A.E.G.I.S.**: International peacekeeping agency
- **SERPENT**: Terrorist organization seeking world domination
- **Ferros Technologies**: Advanced technology corporation
- **Starborne Protectors**: Intergalactic defenders

#### Major Threats

- **Kronus**: Cosmic warlord seeking to eliminate half of all life
- **Nexon**: Rogue AI determined to eradicate humanity
- **SERPENT**: Decentralized terrorist network
- **Crimson Void**: War criminal and terrorist leader

#### Cosmic Artifacts

**Prime Crystals** - Six ancient singularities that control fundamental aspects of reality:
- **Void Crystal** (Space): Teleportation and spatial manipulation
- **Psyche Crystal** (Mind): Mental powers and consciousness control
- **Flux Crystal** (Reality): Matter and reality manipulation
- **Force Crystal** (Power): Immense destructive energy
- **Temporal Crystal** (Time): Time manipulation and travel
- **Essence Crystal** (Soul): Control over life and death

#### Advanced Technologies

- **Zerium**: Rare metal that absorbs kinetic energy
- **Plasma Core**: Revolutionary clean energy source
- **Quantum Particles**: Allow size manipulation and access to Subatomic Dimension
- **Apex Serum**: Enhancement formula creating super-soldiers

#### Key Locations

- **Nova Centrum**: Major metropolitan center (analog to New York)
- **Zephyria**: Technologically advanced hidden nation
- **Valdoria**: Realm of god-like beings
- **Terra Prime**: The home planet (Earth)

## Document Categories

### Heroes (11 documents)
- Ferrum Sentinel (technological genius)
- Patriot Vanguard (super-soldier)
- Thorak (god of thunder)
- Titan Rage (gamma-powered behemoth)
- Shadow Asp (master spy)
- Web Striker (wall-crawler)
- Archmage Vex (sorcerer supreme)
- Shadow Predator (royal protector)
- Crimson Sorceress (reality manipulator)
- Stellar Guardian (cosmic protector)
- Micro Warrior (size-changing hero)

### Organizations (3 documents)
- Vanguard Coalition
- A.E.G.I.S.
- SERPENT

### Villains (2 documents)
- Kronus
- Nexon

### Technology & Artifacts (6 documents)
- Prime Crystals
- Zerium
- Plasma Core
- Quantum Particles
- Apex Serum
- Temporal Orb

### Locations (3 documents)
- Zephyria
- Valdoria
- Nova Centrum (within other documents)

### Concepts & Events (4 documents)
- Sokardia Protocols
- Crystal War
- Subatomic Dimension
- Coalition Fracture

### Supporting Characters (3 documents)
- Sentinel Optic
- Malkor
- Frost Operative

## Term Mapping

All Marvel terms have been systematically replaced. Examples:

| Original (Marvel) | Replacement (Nexus Chronicles) |
|------------------|-------------------------------|
| Iron Man | Ferrum Sentinel |
| Tony Stark | Viktor Ferros |
| Avengers | Vanguard Coalition |
| S.H.I.E.L.D. | A.E.G.I.S. |
| Infinity Stones | Prime Crystals |
| Vibranium | Zerium |
| New York | Nova Centrum |
| Earth | Terra Prime |
| Thanos | Kronus |
| Captain America | Patriot Vanguard |

**Complete mapping**: See [terms_map.json](../terms_map.json)

## Usage with RAG

This knowledge base is designed to be used with:
- Vector databases (ChromaDB, FAISS, Pinecone, etc.)
- Embedding models (sentence-transformers, OpenAI embeddings, etc.)
- LLMs (GPT-4, Claude, Llama, etc.)

### Example Questions

To test if your RAG system is working correctly, try questions like:

1. "Who is Ferrum Sentinel?" *(Should retrieve iron_man.md)*
2. "What are the Prime Crystals?" *(Should retrieve infinity_stones.md)*
3. "Tell me about the Vanguard Coalition" *(Should retrieve avengers.md)*
4. "What is Zerium used for?" *(Should retrieve vibranium.md and related docs)*
5. "Who leads Zephyria?" *(Should retrieve wakanda.md and black_panther.md)*

If the LLM cannot answer these questions without your RAG system, you've successfully created a knowledge base invisible to the model's training data.

## File Structure

```
knowledge_base/
├── README.md (this file)
├── ant_man.md
├── arc_reactor.md
├── asgard.md
├── avengers.md
├── black_panther.md
├── black_widow.md
├── captain_america.md
├── captain_marvel.md
├── chitauri.md
├── doctor_strange.md
├── guardians_of_galaxy.md
├── hawkeye.md
├── hulk.md
├── hydra.md
├── infinity_stones.md
├── iron_man.md
├── loki.md
├── pym_particles.md
├── quantum_realm.md
├── scarlet_witch.md
├── shield.md
├── sokovia_accords.md
├── spider_man.md
├── super_soldier_serum.md
├── thanos.md
├── thor.md
├── time_stone.md
├── ultron.md
├── vibranium.md
├── vision.md
├── wakanda.md
└── winter_soldier.md
```

## Generation Process

1. **Content Creation**: Original descriptions written based on general Marvel knowledge
2. **Term Mapping**: 116 key Marvel terms mapped to fictional equivalents
3. **Automated Replacement**: Python script applied term replacements consistently
4. **Quality Check**: Manual verification of logical consistency

## Verification

To verify this knowledge base is truly unknown to an LLM:

1. **Without RAG**: Ask an LLM "Who is Ferrum Sentinel?" - it should not know
2. **With RAG**: Same question should be answered correctly using retrieved context
3. **Compare**: The RAG version should cite information from the knowledge base

---

**Created**: December 2025
**Version**: 1.0
**Documents**: 32
**Terms Mapped**: 116
