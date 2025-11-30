-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1:3306
-- Tiempo de generación: 29-11-2025 a las 18:26:32
-- Versión del servidor: 9.1.0
-- Versión de PHP: 8.3.14

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `ecotech_db`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `departamentos`
--

DROP TABLE IF EXISTS `departamentos`;
CREATE TABLE IF NOT EXISTS `departamentos` (
  `id_departamento` int NOT NULL AUTO_INCREMENT,
  `nombre` varchar(100) NOT NULL,
  `id_gerente` int DEFAULT NULL,
  PRIMARY KEY (`id_departamento`),
  KEY `id_gerente` (`id_gerente`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Volcado de datos para la tabla `departamentos`
--

INSERT INTO `departamentos` (`id_departamento`, `nombre`, `id_gerente`) VALUES
(1, 'Desarrollo Sostenible', 1),
(2, 'Recursos Humanos', 2),
(3, 'Finanzas y Contabilidad', 5),
(4, 'Operaciones y Logística', 6),
(5, 'TI y Soporte', 3);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `empleados`
--

DROP TABLE IF EXISTS `empleados`;
CREATE TABLE IF NOT EXISTS `empleados` (
  `id_empleado` int NOT NULL AUTO_INCREMENT,
  `rut` varchar(20) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `direccion` varchar(200) DEFAULT NULL,
  `telefono` varchar(20) DEFAULT NULL,
  `correo` varchar(100) DEFAULT NULL,
  `fecha_contrato` date DEFAULT NULL,
  `salario` decimal(10,2) DEFAULT NULL,
  `id_departamento` int DEFAULT NULL,
  `rol` varchar(20) DEFAULT 'empleado',
  PRIMARY KEY (`id_empleado`),
  UNIQUE KEY `rut` (`rut`),
  UNIQUE KEY `correo` (`correo`),
  KEY `id_departamento` (`id_departamento`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Volcado de datos para la tabla `empleados`
--

INSERT INTO `empleados` (`id_empleado`, `rut`, `nombre`, `direccion`, `telefono`, `correo`, `fecha_contrato`, `salario`, `id_departamento`, `rol`) VALUES
(1, '12.345.678-9', 'Juan Pérez Soto', 'Av. Providencia 1234, Santiago', '+56911223344', 'jperez@ecotech.cl', '2022-03-15', 2200000.00, 1, 'gerente'),
(2, '9.876.543-2', 'María González Ruiz', 'Calle Valparaíso 55, Viña del Mar', '+56999887766', 'mgonzalez@ecotech.cl', '2021-06-01', 1500000.00, 2, 'gerente'),
(3, '15.432.109-K', 'Carlos Tapia Lagos', 'Alameda 450, Santiago', '+56955443322', 'ctapia@ecotech.cl', '2023-01-10', 1850000.00, 5, 'gerente'),
(4, '18.999.888-7', 'Ana López Torres', 'Av. Grecia 2020, Ñuñoa', '+56966778899', 'alopez@ecotech.cl', '2022-11-20', 1100000.00, 1, 'empleado'),
(5, '10.111.222-3', 'Roberto Díaz Silva', 'Pajaritos 3030, Maipú', '+56922334455', 'rdiaz@ecotech.cl', '2020-05-05', 1800000.00, 3, 'gerente'),
(6, '13.444.555-6', 'Sofía Vergara Araya', 'Calle Larga 77, Concepción', '+56977778888', 'svergara@ecotech.cl', '2019-08-14', 1900000.00, 4, 'gerente');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `empleados_proyectos`
--

DROP TABLE IF EXISTS `empleados_proyectos`;
CREATE TABLE IF NOT EXISTS `empleados_proyectos` (
  `id_empleado` int NOT NULL,
  `id_proyecto` int NOT NULL,
  PRIMARY KEY (`id_empleado`,`id_proyecto`),
  KEY `id_proyecto` (`id_proyecto`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Volcado de datos para la tabla `empleados_proyectos`
--

INSERT INTO `empleados_proyectos` (`id_empleado`, `id_proyecto`) VALUES
(1, 1),
(4, 2),
(3, 3),
(1, 4),
(6, 4);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `indicadores_economicos`
--

DROP TABLE IF EXISTS `indicadores_economicos`;
CREATE TABLE IF NOT EXISTS `indicadores_economicos` (
  `id_indicador` int NOT NULL AUTO_INCREMENT,
  `nombre_indicador` varchar(50) DEFAULT NULL,
  `valor` decimal(10,2) DEFAULT NULL,
  `fecha_valor` date DEFAULT NULL,
  `fecha_consulta` datetime DEFAULT CURRENT_TIMESTAMP,
  `origen` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`id_indicador`)
) ENGINE=MyISAM DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `proyectos`
--

DROP TABLE IF EXISTS `proyectos`;
CREATE TABLE IF NOT EXISTS `proyectos` (
  `id_proyecto` int NOT NULL AUTO_INCREMENT,
  `nombre` varchar(100) NOT NULL,
  `descripcion` text,
  `fecha_inicio` date DEFAULT NULL,
  PRIMARY KEY (`id_proyecto`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Volcado de datos para la tabla `proyectos`
--

INSERT INTO `proyectos` (`id_proyecto`, `nombre`, `descripcion`, `fecha_inicio`) VALUES
(1, 'Instalación Paneles Solares Norte', 'Implementación de parque solar en Antofagasta para mineras.', '2023-02-01'),
(2, 'Reforestación Zona Sur', 'Plantación de árboles nativos en la región de La Araucanía.', '2023-05-15'),
(3, 'Reciclaje Corporativo Santiago', 'Sistema de gestión de residuos para oficinas en Las Condes.', '2023-08-10'),
(4, 'Auditoría Energética', 'Evaluación de consumo eléctrico en plantas industriales.', '2023-09-01');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `registro_tiempo`
--

DROP TABLE IF EXISTS `registro_tiempo`;
CREATE TABLE IF NOT EXISTS `registro_tiempo` (
  `id_registro` int NOT NULL AUTO_INCREMENT,
  `fecha` date NOT NULL,
  `horas` int NOT NULL,
  `descripcion` text,
  `id_empleado` int DEFAULT NULL,
  `id_proyecto` int DEFAULT NULL,
  PRIMARY KEY (`id_registro`),
  KEY `id_empleado` (`id_empleado`),
  KEY `id_proyecto` (`id_proyecto`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Volcado de datos para la tabla `registro_tiempo`
--

INSERT INTO `registro_tiempo` (`id_registro`, `fecha`, `horas`, `descripcion`, `id_empleado`, `id_proyecto`) VALUES
(1, '2023-10-01', 8, 'Levantamiento de terreno en Antofagasta', 1, 1),
(2, '2023-10-02', 5, 'Reunión con proveedores de paneles', 1, 1),
(3, '2023-10-03', 4, 'Configuración de servidores para monitoreo', 3, 3),
(4, '2023-10-04', 8, 'Visita a predio para reforestación', 4, 2),
(5, '2023-10-05', 6, 'Análisis de facturas eléctricas cliente Alpha', 1, 4);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `usuarios`
--

DROP TABLE IF EXISTS `usuarios`;
CREATE TABLE IF NOT EXISTS `usuarios` (
  `id_usuario` int NOT NULL AUTO_INCREMENT,
  `username` varchar(50) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `rol` varchar(20) DEFAULT 'empleado',
  PRIMARY KEY (`id_usuario`),
  UNIQUE KEY `username` (`username`)
) ENGINE=MyISAM AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Volcado de datos para la tabla `usuarios`
--

INSERT INTO `usuarios` (`id_usuario`, `username`, `password_hash`, `rol`) VALUES
(2, 'admin', '$2b$12$MryX37W/L/Rx2o1F0NO2Pe7ANIJLSrjNFZ3IJzq2XvG4vFEz90KOu', 'admin');
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;