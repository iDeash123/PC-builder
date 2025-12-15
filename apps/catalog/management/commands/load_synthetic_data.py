from django.core.management.base import BaseCommand
from apps.catalog.models import Component, PCBuild, BuildComponent, Game, Benchmark, ComponentType
from decimal import Decimal

class Command(BaseCommand):
    help = 'Loads synthetic data based on screenshots'

    def handle(self, *args, **kwargs):
        self.stdout.write('Deleting old data...')
        Component.objects.all().delete()
        PCBuild.objects.all().delete()
        Game.objects.all().delete()
        
        self.stdout.write('Creating Components...')
        
        # CPUs
        cpus = [
            ("Intel Core i5-14400F", "Intel", 200),
            ("Intel Core i7-14700KF", "Intel", 400),
            ("Intel Core Ultra 7 265KF", "Intel", 450),
            ("Intel Core Ultra 9 285K", "Intel", 600),
            ("AMD Ryzen 5 9600X", "AMD", 250),
            ("AMD Ryzen 7 9700X", "AMD", 350),
            ("AMD Ryzen 7 9800X3D", "AMD", 500),
        ]
        cpu_objs = {}
        for name, brand, price in cpus:
            c = Component.objects.create(
                name=name,
                slug=name.lower().replace(' ', '-'),
                type=ComponentType.CPU,
                brand=brand,
                price=Decimal(price),
                specs={"socket": "Unknown", "cores": "Unknown"}
            )
            cpu_objs[name] = c

        # GPUs
        gpus = [
            ("GeForce RTX 3050", "NVIDIA", 250),
            ("GeForce RTX 5060", "NVIDIA", 350),
            ("GeForce RTX 5060 Ti", "NVIDIA", 450),
            ("GeForce RTX 5070", "NVIDIA", 600),
            ("GeForce RTX 5080", "NVIDIA", 1000),
            ("GeForce RTX 5090", "NVIDIA", 1600),
        ]
        gpu_objs = {}
        for name, brand, price in gpus:
            c = Component.objects.create(
                name=name,
                slug=name.lower().replace(' ', '-'),
                type=ComponentType.GPU,
                brand=brand,
                price=Decimal(price),
                specs={"vram": "Unknown"}
            )
            gpu_objs[name] = c

        # RAM
        rams = [
            ("16GB DDR5", "Generic", 80),
            ("32GB DDR5", "Generic", 150),
            ("64GB DDR5", "Generic", 280),
            ("128GB DDR5", "Generic", 500),
        ]
        ram_objs = {}
        for name, brand, price in rams:
            c = Component.objects.create(
                name=name,
                slug=name.lower().replace(' ', '-'),
                type=ComponentType.RAM,
                brand=brand,
                price=Decimal(price),
                specs={"speed": "Unknown"}
            )
            ram_objs[name] = c

        # Storage
        storages = [
            ("1TB SSD", "Generic", 60),
            ("2TB SSD", "Generic", 120),
            ("4TB SSD", "Generic", 250),
            ("8TB SSD", "Generic", 500),
        ]
        storage_objs = {}
        for name, brand, price in storages:
            c = Component.objects.create(
                name=name,
                slug=name.lower().replace(' ', '-'),
                type=ComponentType.STORAGE,
                brand=brand,
                price=Decimal(price),
                specs={"interface": "NVMe"}
            )
            storage_objs[name] = c

        # Cases
        cases = [
            ("H3 Flow", "NZXT", 90),
            ("H9 Flow", "NZXT", 160),
        ]
        case_objs = {}
        for name, brand, price in cases:
            c = Component.objects.create(
                name=name,
                slug=name.lower().replace(' ', '-'),
                type=ComponentType.CASE,
                brand=brand,
                price=Decimal(price),
                specs={"form_factor": "ATX"}
            )
            case_objs[name] = c

        # OS
        os_win11 = Component.objects.create(
            name="Windows 11 Home",
            slug="windows-11-home",
            type=ComponentType.OS,
            brand="Microsoft",
            price=Decimal(120)
        )

        self.stdout.write('Creating PC Builds...')

        # Player One: H3 Edition
        p1 = PCBuild.objects.create(
            name="Player One: H3 Edition",
            slug="player-one-h3-edition",
            description="Entry level gaming PC",
            base_price=Decimal(749.00)
        )
        # Components for P1
        BuildComponent.objects.create(build=p1, component=cpu_objs["Intel Core i5-14400F"], is_default=True)
        BuildComponent.objects.create(build=p1, component=gpu_objs["GeForce RTX 3050"], is_default=True)
        BuildComponent.objects.create(build=p1, component=ram_objs["16GB DDR5"], is_default=True)
        BuildComponent.objects.create(build=p1, component=storage_objs["1TB SSD"], is_default=True)
        BuildComponent.objects.create(build=p1, component=case_objs["H3 Flow"], is_default=True)
        BuildComponent.objects.create(build=p1, component=os_win11, is_default=True)

        # Player Three
        p3 = PCBuild.objects.create(
            name="Player Three",
            slug="player-three",
            description="High-end gaming PC",
            base_price=Decimal(2999.00)
        )
        # Components for P3 (Based on previous screenshot)
        BuildComponent.objects.create(build=p3, component=cpu_objs["Intel Core Ultra 7 265KF"], is_default=True)
        BuildComponent.objects.create(build=p3, component=gpu_objs["GeForce RTX 5080"], is_default=True)
        BuildComponent.objects.create(build=p3, component=ram_objs["32GB DDR5"], is_default=True)
        BuildComponent.objects.create(build=p3, component=storage_objs["2TB SSD"], is_default=True)
        BuildComponent.objects.create(build=p3, component=case_objs["H9 Flow"], is_default=True)
        BuildComponent.objects.create(build=p3, component=os_win11, is_default=True)

        self.stdout.write('Creating Games and Benchmarks...')
        
        games_data = [
            ("Battlefield 6", 0),
            ("Counter-Strike: Global Offensive", 150),
            ("Fortnite", 30),
            ("Marvel Rivals", 30),
            ("Minecraft", 40),
            ("Playerunknown's Battlegrounds", 110),
            ("Starfield", 40),
            ("Valorant", 335),
        ]

        for game_name, fps in games_data:
            g = Game.objects.create(name=game_name)
            # Assigning these benchmarks to Player One for now as it matches the "low" FPS in BF6/Starfield potentially?
            # Or maybe these are just sample numbers.
            Benchmark.objects.create(
                build=p1,
                game=g,
                fps_1080p=fps
            )

        self.stdout.write(self.style.SUCCESS('Successfully loaded synthetic data'))
