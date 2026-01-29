graph TD
    A[N Pole] -- Magnetic Field --> B[S Pole];
    A -- B --> Coil;
    Coil(Rectangular Coil) -- Rotates --> Rotor(Rotor/Axis);
    Coil -- Connected to --> SR1(Slip Ring 1);
    Coil -- Connected to --> SR2(Slip Ring 2);
    SR1 -- Contact --> BR1(Brush 1);
    SR2 -- Contact --> BR2(Brush 2);
    BR1 -- To External Circuit --> E(External Load);
    BR2 -- To External Circuit --> E;
    Rotor -- Mechanical Energy --> Coil;

    style Coil fill:#f9f,stroke:#333,stroke-width:2px;
    style A fill:#ccf,stroke:#333,stroke-width:2px;
    style B fill:#ccf,stroke:#333,stroke-width:2px;
    style E fill:#ff9,stroke:#333,stroke-width:2px;

    subgraph AC Generator
        A
        B
        Coil
        Rotor
        SR1
        SR2
        BR1
        BR2
    end
