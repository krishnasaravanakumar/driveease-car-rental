CAR_CATEGORIES = [
    "Hatchback",
    "Sedan",
    "SUV",
    "Luxury",
    "Sports",
    "Supercar",
    "Electric",
    "Hybrid",
    "Convertible",
    "Coupe",
    "Off-Road",
    "Pickup Truck",
    "MPV & Van",
    "Classic"
]

BRAND_GROUPS = [
    "Indian Car Brands",
    "International in India",
    "Luxury Car Brands",
    "Popular International"
]

SAMPLE_CARS = [
    {
        "brand": "Tesla",
        "name": "Model S",
        "category": "Electric",
        "brand_group": "Popular International",
        "price_per_day": 6500,
        "image_url": "/static/images/cars/tesla-model-s.jpg",
        "description": "Premium electric luxury sedan with autopilot and long-range battery."
    },
    {
        "brand": "Porsche",
        "name": "911 Carrera",
        "category": "Luxury",
        "brand_group": "Luxury Car Brands",
        "price_per_day": 12000,
        "image_url": "/static/images/cars/porsche-911-carrera.jpg",
        "description": "An iconic rear-engine grand tourer crafted for exhilarating drives."
    },
    {
        "brand": "Ford",
        "name": "Mustang GT",
        "category": "Sports",
        "brand_group": "Popular International",
        "price_per_day": 9000,
        "image_url": "/static/images/cars/ford-mustang-gt.jpg",
        "description": "Powerful V8 performance coupe with bold styling and responsive handling."
    },
    {
        "brand": "Mercedes-Benz",
        "name": "C-Class",
        "category": "Luxury",
        "brand_group": "Luxury Car Brands",
        "price_per_day": 8500,
        "image_url": "/static/images/cars/mercedes-benz-c-class.jpg",
        "description": "An elegant executive sedan combining comfort, safety, and refinement."
    },
    {
        "brand": "Land Rover",
        "name": "Range Rover",
        "category": "SUV",
        "brand_group": "Luxury Car Brands",
        "price_per_day": 10000,
        "image_url": "/static/images/cars/land-rover-range-rover.jpg",
        "description": "A spacious, all-terrain luxury SUV built for effortless road trips."
    },
    {
        "brand": "Maruti Suzuki",
        "name": "Swift",
        "category": "Hatchback",
        "brand_group": "Indian Car Brands",
        "price_per_day": 1800,
        "image_url": "/static/images/cars/maruti-suzuki-swift.jpg",
        "description": "A nimble, fuel-efficient hatchback ideal for daily city commutes."
    },
    {
        "brand": "Honda",
        "name": "Civic Hatchback",
        "category": "Hatchback",
        "brand_group": "International in India",
        "price_per_day": 2400,
        "image_url": "/static/images/cars/honda-civic-hatchback.jpg",
        "description": "Versatile compact hatchback with generous boot space and smooth ride."
    },
    {
        "brand": "BMW",
        "name": "3 Series",
        "category": "Sedan",
        "brand_group": "Luxury Car Brands",
        "price_per_day": 6200,
        "image_url": "/static/images/cars/bmw-3-series.jpg",
        "description": "Balanced executive sedan delivering crisp handling and cabin comfort."
    },
    {
        "brand": "Audi",
        "name": "A4",
        "category": "Sedan",
        "brand_group": "Luxury Car Brands",
        "price_per_day": 5800,
        "image_url": "/static/images/cars/audi-a4.jpg",
        "description": "Refined Quattro sedan featuring digital cockpit and quiet highway cruising."
    },
    {
        "brand": "Toyota",
        "name": "RAV4",
        "category": "SUV",
        "brand_group": "International in India",
        "price_per_day": 4500,
        "image_url": "/static/images/cars/toyota-rav4.jpg",
        "description": "Dependable five-seater SUV built for family errands and weekend getaways."
    },
    {
        "brand": "Ferrari",
        "name": "488 GTB",
        "category": "Sports",
        "brand_group": "Luxury Car Brands",
        "price_per_day": 25000,
        "image_url": "/static/images/cars/ferrari-488-gtb.jpg",
        "description": "Twin-turbo V8 Italian sports car delivering razor-sharp track dynamics."
    },
    {
        "brand": "Lamborghini",
        "name": "Huracán",
        "category": "Supercar",
        "brand_group": "Luxury Car Brands",
        "price_per_day": 28000,
        "image_url": "/static/images/cars/lamborghini-hurac-n.jpg",
        "description": "Naturally aspirated V10 supercar with unmistakable wedge styling."
    },
    {
        "brand": "Lamborghini",
        "name": "Aventador",
        "category": "Supercar",
        "brand_group": "Luxury Car Brands",
        "price_per_day": 32000,
        "image_url": "/static/images/cars/lamborghini-aventador.jpg",
        "description": "Flagship V12 exotic supercar engineered for headline-grabbing occasions."
    },
    {
        "brand": "Tesla",
        "name": "Model 3",
        "category": "Electric",
        "brand_group": "Popular International",
        "price_per_day": 4800,
        "image_url": "/static/images/cars/tesla-model-3.jpg",
        "description": "Minimalist all-electric sedan with instant torque and zero tailpipe emissions."
    },
    {
        "brand": "Toyota",
        "name": "Camry Hybrid",
        "category": "Hybrid",
        "brand_group": "International in India",
        "price_per_day": 3800,
        "image_url": "/static/images/cars/toyota-camry-hybrid.jpg",
        "description": "Fuel-sipping petrol-electric hybrid ideal for smooth long-distance touring."
    },
    {
        "brand": "Audi",
        "name": "A3 e-tron",
        "category": "Hybrid",
        "brand_group": "Luxury Car Brands",
        "price_per_day": 5200,
        "image_url": "/static/images/cars/audi-a3-e-tron.jpg",
        "description": "Plug-in hybrid blending electric city commutes with turbocharged range."
    },
    {
        "brand": "Porsche",
        "name": "356 Speedster",
        "category": "Convertible",
        "brand_group": "Luxury Car Brands",
        "price_per_day": 14000,
        "image_url": "/static/images/cars/porsche-356-speedster.jpg",
        "description": "Open-top grand cruiser tailored for scenic coastal and mountain drives."
    },
    {
        "brand": "BMW",
        "name": "Z4 Roadster",
        "category": "Convertible",
        "brand_group": "Luxury Car Brands",
        "price_per_day": 11500,
        "image_url": "/static/images/cars/bmw-z4-roadster.jpg",
        "description": "Sleek two-seat soft-top convertible built for sunny weekend escapes."
    },
    {
        "brand": "BMW",
        "name": "M4 Coupe",
        "category": "Coupe",
        "brand_group": "Luxury Car Brands",
        "price_per_day": 9500,
        "image_url": "/static/images/cars/bmw-m4-coupe.jpg",
        "description": "Aggressive two-door performance coupe with precision chassis tuning."
    },
    {
        "brand": "Audi",
        "name": "A5 Coupe",
        "category": "Coupe",
        "brand_group": "Luxury Car Brands",
        "price_per_day": 7800,
        "image_url": "/static/images/cars/audi-a5-coupe.jpg",
        "description": "Sculpted luxury two-door grand coupe with all-wheel-drive confidence."
    },
    {
        "brand": "Jeep",
        "name": "Wrangler Rubicon",
        "category": "Off-Road",
        "brand_group": "International in India",
        "price_per_day": 5500,
        "image_url": "/static/images/cars/jeep-wrangler-rubicon.jpg",
        "description": "Trail-rated 4x4 adventure vehicle ready for mud, rocks, and hill climbs."
    },
    {
        "brand": "Mercedes-Benz",
        "name": "G-Class",
        "category": "Off-Road",
        "brand_group": "Luxury Car Brands",
        "price_per_day": 16000,
        "image_url": "/static/images/cars/mercedes-benz-g-class.jpg",
        "description": "Iconic boxy luxury off-roader pairing triple lockers with plush leather."
    },
    {
        "brand": "Ford",
        "name": "F-150",
        "category": "Pickup Truck",
        "brand_group": "Popular International",
        "price_per_day": 6000,
        "image_url": "/static/images/cars/ford-f-150.jpg",
        "description": "Heavy-duty crew-cab pickup with expansive cargo bed and towing strength."
    },
    {
        "brand": "Land Rover",
        "name": "Defender 110 Utility",
        "category": "Pickup Truck",
        "brand_group": "Luxury Car Brands",
        "price_per_day": 8800,
        "image_url": "/static/images/cars/land-rover-defender-110-utility.jpg",
        "description": "Rugged utility expedition truck built for hauling gear off the grid."
    },
    {
        "brand": "Volkswagen",
        "name": "California Camper",
        "category": "MPV & Van",
        "brand_group": "International in India",
        "price_per_day": 5200,
        "image_url": "/static/images/cars/volkswagen-california-camper.jpg",
        "description": "Road-trip camper van equipped for group travel and outdoor camping."
    },
    {
        "brand": "Volkswagen",
        "name": "Transporter MPV",
        "category": "MPV & Van",
        "brand_group": "International in India",
        "price_per_day": 4200,
        "image_url": "/static/images/cars/volkswagen-transporter-mpv.jpg",
        "description": "Spacious multi-purpose family van ideal for airport transfers and tours."
    },
    {
        "brand": "Ford",
        "name": "Mustang 1967",
        "category": "Classic",
        "brand_group": "Popular International",
        "price_per_day": 13000,
        "image_url": "/static/images/cars/ford-mustang-1967.jpg",
        "description": "Restored vintage American muscle classic perfect for weddings and shoots."
    },
    {
        "brand": "Volkswagen",
        "name": "Type 2 Microbus",
        "category": "Classic",
        "brand_group": "International in India",
        "price_per_day": 6800,
        "image_url": "/static/images/cars/volkswagen-type-2-microbus.jpg",
        "description": "Retro two-tone surf bus bringing nostalgic charm to any celebration."
    },
    {
        "brand": "Tata Motors",
        "name": "Nexon EV",
        "category": "Electric",
        "brand_group": "Indian Car Brands",
        "price_per_day": 2600,
        "image_url": "/static/images/cars/tata-motors-nexon-ev.jpg",
        "description": "India's favorite 5-star safety electric SUV with crisp city range."
    },
    {
        "brand": "Mahindra",
        "name": "Thar ROXX",
        "category": "Off-Road",
        "brand_group": "Indian Car Brands",
        "price_per_day": 3400,
        "image_url": "/static/images/cars/mahindra-thar-roxx.jpg",
        "description": "Rugged Indian 4x4 lifestyle SUV ready for highways and mountain trails."
    },
    {
        "brand": "Force Motors",
        "name": "Gurkha 4x4",
        "category": "Off-Road",
        "brand_group": "Indian Car Brands",
        "price_per_day": 3200,
        "image_url": "/static/images/cars/force-motors-gurkha-4x4.jpg",
        "description": "Expedition-built off-roader featuring snorkel intake and locking differentials."
    },
    {
        "brand": "Hindustan Motors",
        "name": "Ambassador Classic",
        "category": "Classic",
        "brand_group": "Indian Car Brands",
        "price_per_day": 2900,
        "image_url": "/static/images/cars/hindustan-motors-ambassador-classic.jpg",
        "description": "Beloved heritage Indian sedan ideal for weddings, film shoots, and nostalgia."
    },
    {
        "brand": "Premier",
        "name": "Padmini Heritage",
        "category": "Classic",
        "brand_group": "Indian Car Brands",
        "price_per_day": 2500,
        "image_url": "/static/images/cars/premier-padmini-heritage.jpg",
        "description": "Iconic retro Indian compact sedan restored for memorable city drives."
    },
    {
        "brand": "Hyundai",
        "name": "IONIQ 5",
        "category": "Electric",
        "brand_group": "International in India",
        "price_per_day": 4400,
        "image_url": "/static/images/cars/hyundai-ioniq-5.jpg",
        "description": "Award-winning futuristic electric crossover with ultra-fast charging."
    },
    {
        "brand": "Kia",
        "name": "Seltos",
        "category": "SUV",
        "brand_group": "International in India",
        "price_per_day": 2800,
        "image_url": "/static/images/cars/kia-seltos.jpg",
        "description": "Feature-packed compact SUV with panoramic sunroof and ventilated seats."
    },
    {
        "brand": "Škoda",
        "name": "Slavia",
        "category": "Sedan",
        "brand_group": "International in India",
        "price_per_day": 2600,
        "image_url": "/static/images/cars/koda-slavia.png",
        "description": "Turbocharged European sedan offering high ground clearance and spacious cabin."
    },
    {
        "brand": "Renault",
        "name": "Kiger",
        "category": "SUV",
        "brand_group": "International in India",
        "price_per_day": 1900,
        "image_url": "/static/images/cars/renault-kiger.jpg",
        "description": "Agile urban compact SUV with economical turbo-petrol efficiency."
    },
    {
        "brand": "Nissan",
        "name": "X-Trail",
        "category": "SUV",
        "brand_group": "International in India",
        "price_per_day": 4100,
        "image_url": "/static/images/cars/nissan-x-trail.jpg",
        "description": "Refined family SUV offering generous seven-seat comfort for road trips."
    },
    {
        "brand": "MG (Morris Garages)",
        "name": "ZS EV",
        "category": "Electric",
        "brand_group": "International in India",
        "price_per_day": 3100,
        "image_url": "/static/images/cars/mg-morris-garages-zs-ev.jpg",
        "description": "Connected electric SUV with panoramic sky roof and smart driver assists."
    },
    {
        "brand": "Citroën",
        "name": "C5 Aircross",
        "category": "SUV",
        "brand_group": "International in India",
        "price_per_day": 3600,
        "image_url": "/static/images/cars/citro-n-c5-aircross.jpg",
        "description": "French comfort-focused SUV famed for its progressive hydraulic suspension."
    },
    {
        "brand": "BYD",
        "name": "Seal",
        "category": "Electric",
        "brand_group": "International in India",
        "price_per_day": 5200,
        "image_url": "/static/images/cars/byd-seal.jpg",
        "description": "Sleek blade-battery electric fastback with 500+ km range and blistering pace."
    },
    {
        "brand": "Isuzu",
        "name": "D-Max V-Cross",
        "category": "Pickup Truck",
        "brand_group": "International in India",
        "price_per_day": 3900,
        "image_url": "/static/images/cars/isuzu-d-max-v-cross.jpg",
        "description": "Adventure-ready 4WD crew-cab pickup built for long overland expeditions."
    },
    {
        "brand": "VinFast",
        "name": "VF 8",
        "category": "Electric",
        "brand_group": "International in India",
        "price_per_day": 4600,
        "image_url": "/static/images/cars/vinfast-vf-8.jpg",
        "description": "Modern dual-motor electric SUV designed for smart, zero-emission family touring."
    },
    {
        "brand": "Volvo",
        "name": "XC90",
        "category": "Luxury",
        "brand_group": "Luxury Car Brands",
        "price_per_day": 9200,
        "image_url": "/static/images/cars/volvo-xc90.jpg",
        "description": "Scandinavian seven-seat luxury SUV renowned for world-leading safety tech."
    },
    {
        "brand": "Lexus",
        "name": "ES 300h",
        "category": "Hybrid",
        "brand_group": "Luxury Car Brands",
        "price_per_day": 7400,
        "image_url": "/static/images/cars/lexus-es-300h.jpg",
        "description": "Whisper-quiet Japanese luxury hybrid sedan built for serene executive travel."
    },
    {
        "brand": "Jaguar",
        "name": "F-TYPE",
        "category": "Coupe",
        "brand_group": "Luxury Car Brands",
        "price_per_day": 11800,
        "image_url": "/static/images/cars/jaguar-f-type.jpg",
        "description": "Dramatic British grand tourer with roaring exhaust note and poised handling."
    },
    {
        "brand": "MINI",
        "name": "Cooper SE",
        "category": "Hatchback",
        "brand_group": "Luxury Car Brands",
        "price_per_day": 4300,
        "image_url": "/static/images/cars/mini-cooper-se.jpg",
        "description": "Go-kart electric hatchback pairing British charm with nimble city agility."
    },
    {
        "brand": "Maserati",
        "name": "GranTurismo",
        "category": "Coupe",
        "brand_group": "Luxury Car Brands",
        "price_per_day": 18500,
        "image_url": "/static/images/cars/maserati-granturismo.jpg",
        "description": "Italian four-seat grand tourer blending symphony acoustics with effortless pace."
    },
    {
        "brand": "Aston Martin",
        "name": "DB12",
        "category": "Luxury",
        "brand_group": "Luxury Car Brands",
        "price_per_day": 27000,
        "image_url": "/static/images/cars/aston-martin-db12.jpg",
        "description": "Hand-built British super tourer combining bespoke leather with V8 power."
    },
    {
        "brand": "Rolls-Royce",
        "name": "Ghost",
        "category": "Luxury",
        "brand_group": "Luxury Car Brands",
        "price_per_day": 45000,
        "image_url": "/static/images/cars/rolls-royce-ghost.jpg",
        "description": "Ultimate chauffeur-driven ultra-luxury saloon with starlight headliner."
    },
    {
        "brand": "Bentley",
        "name": "Continental GT",
        "category": "Coupe",
        "brand_group": "Luxury Car Brands",
        "price_per_day": 34000,
        "image_url": "/static/images/cars/bentley-continental-gt.jpg",
        "description": "Opulent grand touring coupe uniting handcrafted wood veneer with grand pace."
    },
    {
        "brand": "McLaren",
        "name": "720S",
        "category": "Supercar",
        "brand_group": "Luxury Car Brands",
        "price_per_day": 36000,
        "image_url": "/static/images/cars/mclaren-720s.jpg",
        "description": "Featherweight carbon-tub British supercar with dihedral doors and raw speed."
    },
    {
        "brand": "Lotus",
        "name": "Emira",
        "category": "Sports",
        "brand_group": "Luxury Car Brands",
        "price_per_day": 15500,
        "image_url": "/static/images/cars/lotus-emira.jpg",
        "description": "Pure analog-feel mid-engine sports car crafted for passionate driving enthusiasts."
    },
    {
        "brand": "Chevrolet",
        "name": "Corvette C8",
        "category": "Sports",
        "brand_group": "Popular International",
        "price_per_day": 12500,
        "image_url": "/static/images/cars/chevrolet-corvette-c8.jpg",
        "description": "Mid-engine American sports car offering exotic acceleration at accessible rates."
    },
    {
        "brand": "GMC",
        "name": "Sierra 1500",
        "category": "Pickup Truck",
        "brand_group": "Popular International",
        "price_per_day": 6400,
        "image_url": "/static/images/cars/gmc-sierra-1500.jpg",
        "description": "Full-size premium pickup combining rugged payload capability with plush tech."
    },
    {
        "brand": "Cadillac",
        "name": "Escalade",
        "category": "Luxury",
        "brand_group": "Popular International",
        "price_per_day": 13500,
        "image_url": "/static/images/cars/cadillac-escalade.jpg",
        "description": "Commanding American flagship SUV with curved OLED cockpit and spacious seating."
    },
    {
        "brand": "Dodge",
        "name": "Challenger SRT",
        "category": "Sports",
        "brand_group": "Popular International",
        "price_per_day": 9200,
        "image_url": "/static/images/cars/dodge-challenger-srt.jpg",
        "description": "Unapologetic widebody American muscle coupe built for open highways."
    },
    {
        "brand": "Chrysler",
        "name": "Pacifica Hybrid",
        "category": "MPV & Van",
        "brand_group": "Popular International",
        "price_per_day": 4900,
        "image_url": "/static/images/cars/chrysler-pacifica-hybrid.jpg",
        "description": "Refined family minivan featuring Stow 'n Go seating and plug-in hybrid savings."
    },
    {
        "brand": "Lincoln",
        "name": "Navigator",
        "category": "Luxury",
        "brand_group": "Popular International",
        "price_per_day": 11800,
        "image_url": "/static/images/cars/lincoln-navigator.jpg",
        "description": "Tranquil full-size luxury SUV designed for effortless first-class road travel."
    },
    {
        "brand": "Buick",
        "name": "Enclave",
        "category": "SUV",
        "brand_group": "Popular International",
        "price_per_day": 4700,
        "image_url": "/static/images/cars/buick-enclave.jpg",
        "description": "Quiet-tuned three-row American crossover engineered for smooth highway comfort."
    },
    {
        "brand": "Rivian",
        "name": "R1S",
        "category": "Electric",
        "brand_group": "Popular International",
        "price_per_day": 8900,
        "image_url": "/static/images/cars/rivian-r1s.jpg",
        "description": "All-electric adventure SUV capable of deep water fording and zero-emission trails."
    },
    {
        "brand": "Lucid",
        "name": "Air Grand Touring",
        "category": "Electric",
        "brand_group": "Popular International",
        "price_per_day": 11200,
        "image_url": "/static/images/cars/lucid-air-grand-touring.jpg",
        "description": "Ultra-efficient luxury electric saloon offering class-leading range per charge."
    },
    {
        "brand": "Subaru",
        "name": "Outback",
        "category": "Off-Road",
        "brand_group": "Popular International",
        "price_per_day": 3900,
        "image_url": "/static/images/cars/subaru-outback.jpg",
        "description": "Symmetrical all-wheel-drive tourer loved for snowy passes and camping trips."
    },
    {
        "brand": "Mazda",
        "name": "MX-5 Miata",
        "category": "Convertible",
        "brand_group": "Popular International",
        "price_per_day": 5400,
        "image_url": "/static/images/cars/mazda-mx-5-miata.jpg",
        "description": "Lightweight open-top roadster celebrated worldwide for pure driving joy."
    },
    {
        "brand": "Mitsubishi",
        "name": "Pajero Sport",
        "category": "SUV",
        "brand_group": "Popular International",
        "price_per_day": 4300,
        "image_url": "/static/images/cars/mitsubishi-pajero-sport.jpg",
        "description": "Rally-bred 4x4 SUV engineered for rugged durability and family space."
    },
    {
        "brand": "Suzuki",
        "name": "Jimny",
        "category": "Off-Road",
        "brand_group": "Popular International",
        "price_per_day": 2700,
        "image_url": "/static/images/cars/suzuki-jimny.jpg",
        "description": "Compact ladder-frame 4x4 built to squeeze effortlessly down narrow trails."
    },
    {
        "brand": "Daihatsu",
        "name": "Terios",
        "category": "SUV",
        "brand_group": "Popular International",
        "price_per_day": 2300,
        "image_url": "/static/images/cars/daihatsu-terios.jpg",
        "description": "Practical compact crossover ideal for tight city streets and light touring."
    },
    {
        "brand": "Genesis",
        "name": "G80",
        "category": "Luxury",
        "brand_group": "Popular International",
        "price_per_day": 7600,
        "image_url": "/static/images/cars/genesis-g80.jpg",
        "description": "Korean flagship executive sedan showcasing athletic proportions and rich trim."
    },
    {
        "brand": "Infiniti",
        "name": "QX60",
        "category": "SUV",
        "brand_group": "Popular International",
        "price_per_day": 6800,
        "image_url": "/static/images/cars/infiniti-qx60.jpg",
        "description": "Poised three-row luxury crossover with quilted leather and smooth V6 power."
    },
    {
        "brand": "Acura",
        "name": "NSX",
        "category": "Supercar",
        "brand_group": "Popular International",
        "price_per_day": 22000,
        "image_url": "/static/images/cars/acura-nsx.jpg",
        "description": "Hybrid all-wheel-drive supercar marrying everyday civility with instant boost."
    },
    {
        "brand": "Alfa Romeo",
        "name": "Giulia Quadrifoglio",
        "category": "Sedan",
        "brand_group": "Popular International",
        "price_per_day": 8900,
        "image_url": "/static/images/cars/alfa-romeo-giulia-quadrifoglio.jpg",
        "description": "Passionate Italian sport sedan packed with twin-turbo flair and crisp steering."
    },
    {
        "brand": "Fiat",
        "name": "500e",
        "category": "Electric",
        "brand_group": "Popular International",
        "price_per_day": 2400,
        "image_url": "/static/images/cars/fiat-500e.jpg",
        "description": "Chic Italian electric city car that makes urban parking effortless."
    },
    {
        "brand": "Peugeot",
        "name": "3008",
        "category": "SUV",
        "brand_group": "Popular International",
        "price_per_day": 3400,
        "image_url": "/static/images/cars/peugeot-3008.jpg",
        "description": "Stylish European crossover featuring the signature wrap-around i-Cockpit cabin."
    },
    {
        "brand": "Opel",
        "name": "Astra",
        "category": "Hatchback",
        "brand_group": "Popular International",
        "price_per_day": 2500,
        "image_url": "/static/images/cars/opel-astra.jpg",
        "description": "Crisp German hatchback designed for efficient everyday commuting."
    },
    {
        "brand": "SEAT",
        "name": "Leon",
        "category": "Hatchback",
        "brand_group": "Popular International",
        "price_per_day": 2400,
        "image_url": "/static/images/cars/seat-leon.jpg",
        "description": "Sporty Spanish hatchback balancing lively dynamics with smart fuel economy."
    },
    {
        "brand": "Cupra",
        "name": "Formentor",
        "category": "SUV",
        "brand_group": "Popular International",
        "price_per_day": 4900,
        "image_url": "/static/images/cars/cupra-formentor.jpg",
        "description": "Performance-oriented coupe SUV sculpted with bold bronze accents."
    },
    {
        "brand": "Dacia",
        "name": "Duster",
        "category": "SUV",
        "brand_group": "Popular International",
        "price_per_day": 2200,
        "image_url": "/static/images/cars/dacia-duster.jpg",
        "description": "No-nonsense, value-packed SUV built to handle rough roads effortlessly."
    },
    {
        "brand": "Smart",
        "name": "#1 Electric",
        "category": "Electric",
        "brand_group": "Popular International",
        "price_per_day": 3300,
        "image_url": "/static/images/cars/smart-1-electric.jpg",
        "description": "Playful compact urban EV designed for effortless city mobility."
    },
    {
        "brand": "Polestar",
        "name": "2",
        "category": "Electric",
        "brand_group": "Popular International",
        "price_per_day": 5400,
        "image_url": "/static/images/cars/polestar-2.jpg",
        "description": "Scandinavian electric fastback combining minimalist craft with dynamic handling."
    },
    {
        "brand": "Koenigsegg",
        "name": "Jesko",
        "category": "Supercar",
        "brand_group": "Popular International",
        "price_per_day": 65000,
        "image_url": "/static/images/cars/koenigsegg-jesko.jpg",
        "description": "Swedish megacar engineering marvel built for extreme track aerodynamics."
    },
    {
        "brand": "Bugatti",
        "name": "Chiron",
        "category": "Supercar",
        "brand_group": "Popular International",
        "price_per_day": 75000,
        "image_url": "/static/images/cars/bugatti-chiron.jpg",
        "description": "Quad-turbo W16 hypercar defining the pinnacle of automotive speed and luxury."
    },
    {
        "brand": "Pagani",
        "name": "Huayra",
        "category": "Supercar",
        "brand_group": "Popular International",
        "price_per_day": 68000,
        "image_url": "/static/images/cars/pagani-huayra.jpg",
        "description": "Bespoke Italian carbon-titanium art piece with handcrafted cockpit gauges."
    },
    {
        "brand": "Rimac",
        "name": "Nevera",
        "category": "Supercar",
        "brand_group": "Popular International",
        "price_per_day": 58000,
        "image_url": "/static/images/cars/rimac-nevera.jpg",
        "description": "All-electric quad-motor hypercar delivering record-shattering instant thrust."
    },
    {
        "brand": "Geely",
        "name": "Coolray",
        "category": "SUV",
        "brand_group": "Popular International",
        "price_per_day": 2900,
        "image_url": "/static/images/cars/geely-coolray.jpg",
        "description": "Modern compact crossover loaded with digital displays and peppy turbo power."
    },
    {
        "brand": "Chery",
        "name": "Tiggo 8 Pro",
        "category": "SUV",
        "brand_group": "Popular International",
        "price_per_day": 3500,
        "image_url": "/static/images/cars/chery-tiggo-8-pro.jpg",
        "description": "Seven-seat family SUV delivering upscale cabin finishes at strong value."
    },
    {
        "brand": "Great Wall Motors",
        "name": "Poer Pickup",
        "category": "Pickup Truck",
        "brand_group": "Popular International",
        "price_per_day": 3800,
        "image_url": "/static/images/cars/great-wall-motors-poer-pickup.jpg",
        "description": "Tough dual-cab pickup built for commercial utility and weekend hauling."
    },
    {
        "brand": "Haval",
        "name": "H6 Hybrid",
        "category": "Hybrid",
        "brand_group": "Popular International",
        "price_per_day": 3600,
        "image_url": "/static/images/cars/haval-h6-hybrid.jpg",
        "description": "Refined hybrid SUV balancing family roominess with urban fuel savings."
    },
    {
        "brand": "Hongqi",
        "name": "H9",
        "category": "Luxury",
        "brand_group": "Popular International",
        "price_per_day": 12200,
        "image_url": "/static/images/cars/hongqi-h9.jpg",
        "description": "Stately executive flagship limousine offering sweeping presence and lounge rear seats."
    },
    {
        "brand": "NIO",
        "name": "ET7",
        "category": "Electric",
        "brand_group": "Popular International",
        "price_per_day": 6900,
        "image_url": "/static/images/cars/nio-et7.jpg",
        "description": "High-tech flagship electric sedan featuring autonomous sensing and quiet cabin."
    },
    {
        "brand": "XPeng",
        "name": "P7",
        "category": "Electric",
        "brand_group": "Popular International",
        "price_per_day": 5600,
        "image_url": "/static/images/cars/xpeng-p7.jpg",
        "description": "Sleek aerodynamic EV coupe-sedan engineered for smart connected driving."
    },
    {
        "brand": "Zeekr",
        "name": "001",
        "category": "Electric",
        "brand_group": "Popular International",
        "price_per_day": 6400,
        "image_url": "/static/images/cars/zeekr-001.jpg",
        "description": "Shooting-brake electric grand tourer combining wagon utility with rapid acceleration."
    },
    {
        "brand": "GAC",
        "name": "Aion Y",
        "category": "Electric",
        "brand_group": "Popular International",
        "price_per_day": 3200,
        "image_url": "/static/images/cars/gac-aion-y.jpg",
        "description": "Roomy lounge-like electric crossover built for comfortable urban family trips."
    },
    {
        "brand": "Lynk & Co",
        "name": "01 Hybrid",
        "category": "Hybrid",
        "brand_group": "Popular International",
        "price_per_day": 4100,
        "image_url": "/static/images/cars/lynk-co-01-hybrid.jpg",
        "description": "Subscription-age European-engineered hybrid SUV with bold urban design."
    }
]
