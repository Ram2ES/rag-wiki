# Векторный индекс базы знаний

## Модель эмбеддингов
**paraphrase-multilingual-MiniLM-L12-v2**
- Размерность: 384

## База знаний
Nexus Chronicles - 32 документа

## Статистика индекса
- Документов: 32
- Чанков: 71
- Размер чанка: 500 символов
- Перекрытие: 50 символов

## Время генерации
~10 секунд

# Примеры запросов к индексу
```
Query: 'Who is Ferrum Sentinel?'
----------------------------------------------------------------------

### [Result 1] Source: iron_man.md  
Title: Ferrum Sentinel  
Chunk 1/4  
Content preview: # Ferrum Sentinel  

Ferrum Sentinel is a technological genius and billionaire industrialist who created a powered exoskeleton suit. After being captured by terrorists, he built the first version of his...  

[Result 2] Source: vision.md  
Title: Sentinel Optic  
Chunk 1/2  
Content preview: # Sentinel Optic  

Sentinel Optic is a synthetic being created from advanced AI, Zerium, and the Psyche Crystal. He possesses immense power and wrestles with questions of identity and humanity.  

[Result 3] Source: winter_soldier.md  
Title: Frost Operative  
Chunk 1/2  
Content preview: # Frost Operative  

The Frost Operative is Patriot Vanguard's best friend Buck Arnos, transformed into a brainwashed assassin by SERPENT. He has a cybernetic arm and enhanced abilities.

## Transformat...


Query: 'Кто такой Железный страж?'
----------------------------------------------------------------------

[Result 1] Source: iron_man.md
Title: Ferrum Sentinel
Chunk 1/4
Content preview: # Ferrum Sentinel

Ferrum Sentinel is a technological genius and billionaire industrialist who created a powered exoskeleton suit. After being captured by terrorists, he built the first version of his...


[Result 2] Source: winter_soldier.md
Title: Frost Operative
Chunk 1/2
Content preview: # Frost Operative

The Frost Operative is Patriot Vanguard's best friend Buck Arnos, transformed into a brainwashed assassin by SERPENT. He has a cybernetic arm and enhanced abilities.

## Transformat...


[Result 3] Source: iron_man.md
Title: Ferrum Sentinel
Chunk 2/4
Content preview: ## Background
Viktor Ferros inherited Ferros Technologies from his father and became one of the world's leading weapons manufacturers. His life changed when he was injured and captured during a weapon...


Query: 'What are Prime Crystals?'
----------------------------------------------------------------------

[Result 1] Source: infinity_stones.md
Title: Prime Crystals
Chunk 1/2
Content preview: # Prime Crystals

The Prime Crystals are six singularities that predate the universe. Each stone grants control over a fundamental aspect of existence.

## The Six Stones

### Void Crystal (Void Cube)...


[Result 2] Source: thanos.md
Title: Kronus
Chunk 2/2
Content preview: ## Prime Crystals
Kronus collected all six Prime Crystals, granting control over:
- Space: teleportation
- Mind: mental manipulation
- Reality: matter manipulation
- Power: energy projection
- Time: t...


[Result 3] Source: time_stone.md
Title: Temporal Crystal (Temporal Orb)
Chunk 1/2
Content preview: # Temporal Crystal (Temporal Orb)

The Temporal Crystal is one of the six Prime Crystals, granting its user the ability to manipulate time. It's housed in the Temporal Orb, worn by the Sorcerer Suprem...


Query: 'Что такое Прайм Кристаллы?'
----------------------------------------------------------------------

[Result 1] Source: infinity_stones.md
Title: Prime Crystals
Chunk 1/2
Content preview: # Prime Crystals

The Prime Crystals are six singularities that predate the universe. Each stone grants control over a fundamental aspect of existence.

## The Six Stones

### Void Crystal (Void Cube)...


[Result 2] Source: time_stone.md
Title: Temporal Crystal (Temporal Orb)
Chunk 1/2
Content preview: # Temporal Crystal (Temporal Orb)

The Temporal Crystal is one of the six Prime Crystals, granting its user the ability to manipulate time. It's housed in the Temporal Orb, worn by the Sorcerer Suprem...


[Result 3] Source: vibranium.md
Title: Zerium
Chunk 1/2
Content preview: # Zerium

Zerium is an extraterrestrial metal that arrived in Zephyria via meteor. It's the most versatile substance on Terra Prime with unique properties.

## Properties
- Absorbs kinetic energy and ...


Query: 'Что за организация Стражи Нексуса?'
----------------------------------------------------------------------

[Result 1] Source: shield.md
Title: A.E.G.I.S.
Chunk 1/2
Content preview: # A.E.G.I.S.

A.E.G.I.S. (Advanced Emergency Global Intelligence and Security) is an international peacekeeping agency that deals with superhuman threats.

## Purpose
Founded after World War II, A.E.G...


[Result 2] Source: guardians_of_galaxy.md
Title: Starborne Protectors
Chunk 2/2
Content preview: ## Formation
The team came together while attempting to sell a powerful artifact, discovering they worked well together despite their differences.

## Operations
They take on missions across the galax...


[Result 3] Source: shield.md
Title: A.E.G.I.S.
Chunk 2/2
Content preview: ## Structure
- Director oversees all operations
- Multiple specialized divisions
- Global network of agents
- Advanced technology research facilities

## Resources
- Helicarriers: flying aircraft carr...


Query: 'Где находится Цитадель?'
----------------------------------------------------------------------

[Result 1] Source: asgard.md
Title: Valdoria
Chunk 1/2
Content preview: # Valdoria

Valdoria is one of the Nine Realms, home to the Asgardians who are revered as gods. It exists in a different dimension but is connected to Terra Prime through the Bifrost.

## Description
...


[Result 2] Source: doctor_strange.md
Title: Archmage Vex
Chunk 1/2
Content preview: # Archmage Vex

Archmage Vex is the Sorcerer Supreme, protector of Terra Prime against mystical threats. He was a brilliant neurosurgeon who lost the use of his hands in an accident and sought healing...


[Result 3] Source: thanos.md
Title: Kronus
Chunk 1/2
Content preview: # Kronus

Kronus is a cosmic warlord obsessed with bringing balance to the universe through mass extinction. He seeks the Prime Crystals to achieve his goals.

## Background
Born on the planet Kronar,...
```