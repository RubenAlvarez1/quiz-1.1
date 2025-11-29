-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 24-11-2025 a las 14:46:23
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `quiz`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_group`
--

CREATE TABLE `auth_group` (
  `id` int(11) NOT NULL,
  `name` varchar(150) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_group_permissions`
--

CREATE TABLE `auth_group_permissions` (
  `id` bigint(20) NOT NULL,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_permission`
--

CREATE TABLE `auth_permission` (
  `id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `auth_permission`
--

INSERT INTO `auth_permission` (`id`, `name`, `content_type_id`, `codename`) VALUES
(1, 'Can add log entry', 1, 'add_logentry'),
(2, 'Can change log entry', 1, 'change_logentry'),
(3, 'Can delete log entry', 1, 'delete_logentry'),
(4, 'Can view log entry', 1, 'view_logentry'),
(5, 'Can add permission', 2, 'add_permission'),
(6, 'Can change permission', 2, 'change_permission'),
(7, 'Can delete permission', 2, 'delete_permission'),
(8, 'Can view permission', 2, 'view_permission'),
(9, 'Can add group', 3, 'add_group'),
(10, 'Can change group', 3, 'change_group'),
(11, 'Can delete group', 3, 'delete_group'),
(12, 'Can view group', 3, 'view_group'),
(13, 'Can add user', 4, 'add_user'),
(14, 'Can change user', 4, 'change_user'),
(15, 'Can delete user', 4, 'delete_user'),
(16, 'Can view user', 4, 'view_user'),
(17, 'Can add content type', 5, 'add_contenttype'),
(18, 'Can change content type', 5, 'change_contenttype'),
(19, 'Can delete content type', 5, 'delete_contenttype'),
(20, 'Can view content type', 5, 'view_contenttype'),
(21, 'Can add session', 6, 'add_session'),
(22, 'Can change session', 6, 'change_session'),
(23, 'Can delete session', 6, 'delete_session'),
(24, 'Can view session', 6, 'view_session'),
(25, 'Can add Usuario', 7, 'add_usuario'),
(26, 'Can change Usuario', 7, 'change_usuario'),
(27, 'Can delete Usuario', 7, 'delete_usuario'),
(28, 'Can view Usuario', 7, 'view_usuario'),
(29, 'Can add Administrador', 8, 'add_administrador'),
(30, 'Can change Administrador', 8, 'change_administrador'),
(31, 'Can delete Administrador', 8, 'delete_administrador'),
(32, 'Can view Administrador', 8, 'view_administrador'),
(33, 'Can add Estación', 9, 'add_estacion'),
(34, 'Can change Estación', 9, 'change_estacion'),
(35, 'Can delete Estación', 9, 'delete_estacion'),
(36, 'Can view Estación', 9, 'view_estacion'),
(37, 'Can add Pregunta', 10, 'add_pregunta'),
(38, 'Can change Pregunta', 10, 'change_pregunta'),
(39, 'Can delete Pregunta', 10, 'delete_pregunta'),
(40, 'Can view Pregunta', 10, 'view_pregunta'),
(41, 'Can add Opción', 11, 'add_opcion'),
(42, 'Can change Opción', 11, 'change_opcion'),
(43, 'Can delete Opción', 11, 'delete_opcion'),
(44, 'Can view Opción', 11, 'view_opcion'),
(45, 'Can add Sesión', 12, 'add_sesion'),
(46, 'Can change Sesión', 12, 'change_sesion'),
(47, 'Can delete Sesión', 12, 'delete_sesion'),
(48, 'Can view Sesión', 12, 'view_sesion'),
(49, 'Can add Respuesta', 13, 'add_respuesta'),
(50, 'Can change Respuesta', 13, 'change_respuesta'),
(51, 'Can delete Respuesta', 13, 'delete_respuesta'),
(52, 'Can view Respuesta', 13, 'view_respuesta'),
(53, 'Can add Entrada de Leaderboard', 14, 'add_leaderboard'),
(54, 'Can change Entrada de Leaderboard', 14, 'change_leaderboard'),
(55, 'Can delete Entrada de Leaderboard', 14, 'delete_leaderboard'),
(56, 'Can view Entrada de Leaderboard', 14, 'view_leaderboard');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_user`
--

CREATE TABLE `auth_user` (
  `id` int(11) NOT NULL,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `auth_user`
--

INSERT INTO `auth_user` (`id`, `password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`) VALUES
(1, 'pbkdf2_sha256$600000$4gR1KTznw217yVsD7lddDe$XXPpWvcb+SI9kP6XVRcTXDVwi1hbSk3LdYTo2SKanxM=', '2025-11-24 01:21:19.641995', 1, 'admin', '', '', 'admin@museo.cl', 1, 1, '2025-11-21 14:21:57.931760');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_user_groups`
--

CREATE TABLE `auth_user_groups` (
  `id` bigint(20) NOT NULL,
  `user_id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_user_user_permissions`
--

CREATE TABLE `auth_user_user_permissions` (
  `id` bigint(20) NOT NULL,
  `user_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_admin_log`
--

CREATE TABLE `django_admin_log` (
  `id` int(11) NOT NULL,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext DEFAULT NULL,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint(5) UNSIGNED NOT NULL CHECK (`action_flag` >= 0),
  `change_message` longtext NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_content_type`
--

CREATE TABLE `django_content_type` (
  `id` int(11) NOT NULL,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `django_content_type`
--

INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES
(1, 'admin', 'logentry'),
(3, 'auth', 'group'),
(2, 'auth', 'permission'),
(4, 'auth', 'user'),
(5, 'contenttypes', 'contenttype'),
(8, 'quiz', 'administrador'),
(9, 'quiz', 'estacion'),
(14, 'quiz', 'leaderboard'),
(11, 'quiz', 'opcion'),
(10, 'quiz', 'pregunta'),
(13, 'quiz', 'respuesta'),
(12, 'quiz', 'sesion'),
(7, 'quiz', 'usuario'),
(6, 'sessions', 'session');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_migrations`
--

CREATE TABLE `django_migrations` (
  `id` bigint(20) NOT NULL,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `django_migrations`
--

INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES
(1, 'contenttypes', '0001_initial', '2025-11-21 14:20:14.256727'),
(2, 'auth', '0001_initial', '2025-11-21 14:20:15.055719'),
(3, 'admin', '0001_initial', '2025-11-21 14:20:15.264831'),
(4, 'admin', '0002_logentry_remove_auto_add', '2025-11-21 14:20:15.272312'),
(5, 'admin', '0003_logentry_add_action_flag_choices', '2025-11-21 14:20:15.279498'),
(6, 'contenttypes', '0002_remove_content_type_name', '2025-11-21 14:20:15.360710'),
(7, 'auth', '0002_alter_permission_name_max_length', '2025-11-21 14:20:15.463559'),
(8, 'auth', '0003_alter_user_email_max_length', '2025-11-21 14:20:15.479509'),
(9, 'auth', '0004_alter_user_username_opts', '2025-11-21 14:20:15.486681'),
(10, 'auth', '0005_alter_user_last_login_null', '2025-11-21 14:20:15.552403'),
(11, 'auth', '0006_require_contenttypes_0002', '2025-11-21 14:20:15.557518'),
(12, 'auth', '0007_alter_validators_add_error_messages', '2025-11-21 14:20:15.564801'),
(13, 'auth', '0008_alter_user_username_max_length', '2025-11-21 14:20:15.579853'),
(14, 'auth', '0009_alter_user_last_name_max_length', '2025-11-21 14:20:15.594370'),
(15, 'auth', '0010_alter_group_name_max_length', '2025-11-21 14:20:15.609266'),
(16, 'auth', '0011_update_proxy_permissions', '2025-11-21 14:20:15.618026'),
(17, 'auth', '0012_alter_user_first_name_max_length', '2025-11-21 14:20:15.631436'),
(18, 'sessions', '0001_initial', '2025-11-21 14:20:15.677281'),
(19, 'quiz', '0001_initial', '2025-11-21 14:20:43.632734'),
(20, 'quiz', '0002_pregunta_tiempolimite', '2025-11-21 15:25:05.133390'),
(21, 'quiz', '0003_alter_respuesta_opcion', '2025-11-21 15:39:05.980113');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_session`
--

CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `django_session`
--

INSERT INTO `django_session` (`session_key`, `session_data`, `expire_date`) VALUES
('8uf4fuqxje5yy8mdt7cbsm5hq3hzscqf', '.eJxVjMsOwiAUBf-FtSEgBS8u3fsN5D5AqoYmpV0Z_12bdKHbMzPnpRKuS01rz3MaRZ2VVYffjZAfuW1A7thuk-apLfNIelP0Tru-TpKfl939O6jY67c-ijeO0JysQReFkQKS89FGZgogMJCLbIIBKkAgIZRSPINzQ7ZgRb0_68Y4Lw:1vMTRi:S6NB31s9SKHaeuguG0smfSGDeUjM3defdJioaXrkwQA', '2025-11-22 15:53:14.854902'),
('iku641cngpwalc9g1izq5ck397gbptdi', 'eyJ1c3VhcmlvX2lkIjo2LCJzZXNpb25faWQiOjMzfQ:1vMUvC:ns-K8AoVvWp_C3RSD6Uid-OahY-2pOGNm8mOrljgU0Y', '2025-11-22 17:27:46.725827'),
('mt3dzcgvtb85yggvxn4sgftd4muic1hq', 'eyJ1c3VhcmlvX2lkIjoxMiwic2VzaW9uX2lkIjo1NH0:1vNMOt:u2OgKf6QqQZpX4bKODsnXHIMDVL1opHxR2QYHVqWjDM', '2025-11-25 02:33:59.849861'),
('rn1a7cuqqc10cqnmi170h9kax3svm75w', '.eJxVjMsOwiAUBf-FtSEgBS8u3fsN5D5AqoYmpV0Z_12bdKHbMzPnpRKuS01rz3MaRZ2VVYffjZAfuW1A7thuk-apLfNIelP0Tru-TpKfl939O6jY67c-ijeO0JysQReFkQKS89FGZgogMJCLbIIBKkAgIZRSPINzQ7ZgRb0_68Y4Lw:1vMUtI:jAKJYnijv_CPBWHF02HoF8LmR8JIfN2Yfo91Z_NyVII', '2025-11-22 17:25:48.577452'),
('tfref88be038ne5r8kp5c4nvhpwcbbce', 'eyJ1c3VhcmlvX2lkIjo0LCJzZXNpb25faWQiOjI3fQ:1vMTS3:tnHhyKEORZs-qREzYb5qsptxgrVUBd1gN3q9hJz-1pI', '2025-11-22 15:53:35.236160'),
('txlb1o24ibhifvnnwq77c47d9wfcp5xl', 'eyJ1c3VhcmlvX2lkIjoxMywic2VzaW9uX2lkIjo3MH0:1vNMjX:46q7wmGkiNlw273vHAB7IeguRy8CxbJRwgF8HNjL4lU', '2025-11-25 02:55:19.218554');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `quiz_administrador`
--

CREATE TABLE `quiz_administrador` (
  `id` bigint(20) NOT NULL,
  `email` varchar(254) NOT NULL,
  `user_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `quiz_administrador`
--

INSERT INTO `quiz_administrador` (`id`, `email`, `user_id`) VALUES
(1, 'admin@museo.cl', 1);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `quiz_estacion`
--

CREATE TABLE `quiz_estacion` (
  `id` bigint(20) NOT NULL,
  `nombre` varchar(200) NOT NULL,
  `descripcion` longtext NOT NULL,
  `codigoQR` varchar(100) DEFAULT NULL,
  `fechaRegistro` datetime(6) NOT NULL,
  `fechaModificacion` datetime(6) NOT NULL,
  `activa` tinyint(1) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `quiz_estacion`
--

INSERT INTO `quiz_estacion` (`id`, `nombre`, `descripcion`, `codigoQR`, `fechaRegistro`, `fechaModificacion`, `activa`) VALUES
(5, 'Flora del Biobío', 'Descubre la diversidad de plantas y vegetación nativa de la Región del Biobío.', 'qr_codes/qr_estacion_5_Flora_del_Biobío.png', '2025-11-24 02:05:40.031013', '2025-11-24 02:05:40.048762', 1),
(6, 'Fauna del Biobío', 'Conoce la fauna nativa de la Región del Biobío y sus características únicas.', 'qr_codes/qr_estacion_6_Fauna_del_Biobío.png', '2025-11-24 02:05:40.305936', '2025-11-24 02:05:40.314486', 1),
(7, 'Etnias del Biobío', 'Explora la rica cultura de los pueblos originarios de la Región del Biobío.', 'qr_codes/qr_estacion_7_Etnias_del_Biobío.png', '2025-11-24 02:05:40.548085', '2025-11-24 02:05:40.556220', 1);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `quiz_leaderboard`
--

CREATE TABLE `quiz_leaderboard` (
  `id` bigint(20) NOT NULL,
  `fecha` datetime(6) NOT NULL,
  `posicion` int(11) NOT NULL,
  `usuario_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `quiz_opcion`
--

CREATE TABLE `quiz_opcion` (
  `id` bigint(20) NOT NULL,
  `texto` varchar(500) NOT NULL,
  `esCorrecta` tinyint(1) NOT NULL,
  `pregunta_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `quiz_opcion`
--

INSERT INTO `quiz_opcion` (`id`, `texto`, `esCorrecta`, `pregunta_id`) VALUES
(21, 'Araucaria (Pehuén)', 1, 6),
(22, 'Eucalipto', 0, 6),
(23, 'Pino radiata', 0, 6),
(24, 'Álamo', 0, 6),
(25, 'Coihue', 0, 7),
(26, 'Raulí', 0, 7),
(27, 'Canelo', 1, 7),
(28, 'Roble', 0, 7),
(29, 'Copihue', 0, 8),
(30, 'Canelo (Foye)', 1, 8),
(31, 'Radal', 0, 8),
(32, 'Maitén', 0, 8),
(33, 'Rosa mosqueta', 0, 9),
(34, 'Copihue', 1, 9),
(35, 'Cala', 0, 9),
(36, 'Lirio', 0, 9),
(37, 'Canelo', 0, 10),
(38, 'Laurel', 0, 10),
(39, 'Roble (Pellín)', 1, 10),
(40, 'Ciprés de la cordillera', 0, 10),
(41, 'Raulí', 0, 11),
(42, 'Araucaria', 1, 11),
(43, 'Avellano chileno', 0, 11),
(44, 'Maqui', 0, 11),
(45, 'Boldo', 1, 12),
(46, 'Lavanda', 0, 12),
(47, 'Menta europea', 0, 12),
(48, 'Romero español', 0, 12),
(49, 'Quillay', 0, 13),
(50, 'Ruil', 1, 13),
(51, 'Maitén', 0, 13),
(52, 'Peumo', 0, 13),
(53, 'Helecho común europeo', 0, 14),
(54, 'Helecho palmera (Ampe)', 1, 14),
(55, 'Helecho de Boston', 0, 14),
(56, 'Helecho cola de zorro', 0, 14),
(57, 'Mosqueta', 0, 15),
(58, 'Calafate', 0, 15),
(59, 'Maqui', 1, 15),
(60, 'Murta', 0, 15),
(61, 'Jaguar', 0, 16),
(62, 'Puma', 1, 16),
(63, 'Ocelote', 0, 16),
(64, 'Gato montés', 0, 16),
(65, 'Águila', 0, 17),
(66, 'Halcón peregrino', 0, 17),
(67, 'Chuncho', 1, 17),
(68, 'Cóndor', 0, 17),
(69, 'Rana chilena (Batrachyla)', 1, 18),
(70, 'Rana toro', 0, 18),
(71, 'Sapo verde europeo', 0, 18),
(72, 'Rana arbórea americana', 0, 18),
(73, 'Zarigüeya común', 0, 19),
(74, 'Dromiciops gliroides', 1, 19),
(75, 'Comadreja', 0, 19),
(76, 'Ardilla', 0, 19),
(77, 'Águila mora', 0, 20),
(78, 'Carancho', 0, 20),
(79, 'Cóndor andino', 1, 20),
(80, 'Tucán', 0, 20),
(81, 'Zorro rojo europeo', 0, 21),
(82, 'Zorro culpeo (Chilla)', 1, 21),
(83, 'Zorro ártico', 0, 21),
(84, 'Zorro gris americano', 0, 21),
(85, 'Carpintero negro (Pitío)', 1, 22),
(86, 'Pájaro carpintero europeo', 0, 22),
(87, 'Carpintero norteamericano', 0, 22),
(88, 'Tucán', 0, 22),
(89, 'Salmón del Atlántico', 0, 23),
(90, 'Trucha arcoíris', 0, 23),
(91, 'Bagre chileno (Diplomystes)', 1, 23),
(92, 'Carpa común', 0, 23),
(93, 'Ratón colilargo (Oligoryzomys)', 1, 24),
(94, 'Rata de alcantarilla', 0, 24),
(95, 'Ratón doméstico', 0, 24),
(96, 'Hámster', 0, 24),
(97, 'Culebra de cola larga (Philodryas chamissonis)', 1, 25),
(98, 'Cobra', 0, 25),
(99, 'Cascabel', 0, 25),
(100, 'Pitón', 0, 25),
(101, 'Aymara', 0, 26),
(102, 'Mapuche', 1, 26),
(103, 'Rapa Nui', 0, 26),
(104, 'Diaguita', 0, 26),
(105, 'Cacique', 0, 27),
(106, 'Lonko', 1, 27),
(107, 'Chamán', 0, 27),
(108, 'Toqui', 0, 27),
(109, 'Pueblo guerrero', 0, 28),
(110, 'Gente de la tierra', 1, 28),
(111, 'Hijos del sol', 0, 28),
(112, 'Guardianes del bosque', 0, 28),
(113, 'Quena', 0, 29),
(114, 'Trutruka', 1, 29),
(115, 'Charango', 0, 29),
(116, 'Zampoña', 0, 29),
(117, 'Inti Raymi', 0, 30),
(118, 'Nguillatun', 1, 30),
(119, 'Pachamama', 0, 30),
(120, 'Tinku', 0, 30),
(121, 'Lonko', 0, 31),
(122, 'Weichafe', 0, 31),
(123, 'Machi', 1, 31),
(124, 'Ulmen', 0, 31),
(125, 'Iglú', 0, 32),
(126, 'Tipi', 0, 32),
(127, 'Ruka', 1, 32),
(128, 'Choza', 0, 32),
(129, 'Humitas', 0, 33),
(130, 'Ulpo', 1, 33),
(131, 'Charqui', 0, 33),
(132, 'Sopaipilla', 0, 33),
(133, 'Chueca (Palín)', 1, 34),
(134, 'Rayuela', 0, 34),
(135, 'Tejo', 0, 34),
(136, 'Volantín', 0, 34),
(137, 'Cruz del sur', 0, 35),
(138, 'Kultrun (tambor ceremonial)', 1, 35),
(139, 'Sol de oro', 0, 35),
(140, 'Cóndor', 0, 35);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `quiz_pregunta`
--

CREATE TABLE `quiz_pregunta` (
  `id` bigint(20) NOT NULL,
  `texto` longtext NOT NULL,
  `puntos` int(11) NOT NULL,
  `imageURL` varchar(100) DEFAULT NULL,
  `fechaCreacion` datetime(6) NOT NULL,
  `fechaModificacion` datetime(6) NOT NULL,
  `activa` tinyint(1) NOT NULL,
  `estacion_id` bigint(20) NOT NULL,
  `tiempoLimite` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `quiz_pregunta`
--

INSERT INTO `quiz_pregunta` (`id`, `texto`, `puntos`, `imageURL`, `fechaCreacion`, `fechaModificacion`, `activa`, `estacion_id`, `tiempoLimite`) VALUES
(6, '¿Cuál es el árbol nativo más emblemático de la Región del Biobío?', 10, '', '2025-11-24 02:05:40.053887', '2025-11-24 02:05:40.053895', 1, 5, 30),
(7, '¿Qué árbol nativo se caracteriza por sus hojas perennes y corteza rojiza?', 10, '', '2025-11-24 02:05:40.084675', '2025-11-24 02:05:40.084687', 1, 5, 30),
(8, '¿Cuál de estas especies de flora es considerada sagrada por el pueblo mapuche?', 10, '', '2025-11-24 02:05:40.109507', '2025-11-24 02:05:40.109515', 1, 5, 30),
(9, '¿Qué flor es la flor nacional de Chile y se encuentra en la Región del Biobío?', 10, '', '2025-11-24 02:05:40.131928', '2025-11-24 02:05:40.131936', 1, 5, 30),
(10, '¿Cuál de estos árboles nativos es caducifolio (pierde sus hojas en otoño)?', 10, '', '2025-11-24 02:05:40.153564', '2025-11-24 02:05:40.153573', 1, 5, 30),
(11, '¿Qué árbol nativo del Biobío tiene frutos comestibles llamados piñones?', 10, '', '2025-11-24 02:05:40.175705', '2025-11-24 02:05:40.175717', 1, 5, 30),
(12, '¿Cuál de estas plantas tiene propiedades medicinales y crece silvestre en la región?', 10, '', '2025-11-24 02:05:40.197267', '2025-11-24 02:05:40.197278', 1, 5, 30),
(13, '¿Qué especie arbórea nativa está en peligro de extinción en Chile?', 10, '', '2025-11-24 02:05:40.220850', '2025-11-24 02:05:40.220858', 1, 5, 30),
(14, '¿Cuál de estos helechos nativos es característico de los bosques húmedos del Biobío?', 10, '', '2025-11-24 02:05:40.261973', '2025-11-24 02:05:40.261986', 1, 5, 30),
(15, '¿Qué arbusto nativo produce frutos morados comestibles usados en jugos y mermeladas?', 10, '', '2025-11-24 02:05:40.284262', '2025-11-24 02:05:40.284273', 1, 5, 30),
(16, '¿Cuál es el felino más grande de América presente en la Región del Biobío?', 10, '', '2025-11-24 02:05:40.327199', '2025-11-24 02:05:40.327211', 1, 6, 30),
(17, '¿Qué ave rapaz nocturna es característica de los bosques del Biobío?', 10, '', '2025-11-24 02:05:40.348703', '2025-11-24 02:05:40.348712', 1, 6, 30),
(18, '¿Cuál de estos anfibios nativos habita en los bosques húmedos de la región?', 10, '', '2025-11-24 02:05:40.370895', '2025-11-24 02:05:40.370906', 1, 6, 30),
(19, '¿Qué pequeño marsupial nocturno es conocido como \'monito del monte\'?', 10, '', '2025-11-24 02:05:40.395338', '2025-11-24 02:05:40.395346', 1, 6, 30),
(20, '¿Cuál es la mayor ave voladora de Chile que habita en la cordillera del Biobío?', 10, '', '2025-11-24 02:05:40.416468', '2025-11-24 02:05:40.416480', 1, 6, 30),
(21, '¿Qué zorro nativo es común en la Región del Biobío?', 10, '', '2025-11-24 02:05:40.438462', '2025-11-24 02:05:40.438471', 1, 6, 30),
(22, '¿Qué pájaro carpintero grande es característico de los bosques nativos?', 10, '', '2025-11-24 02:05:40.459830', '2025-11-24 02:05:40.459843', 1, 6, 30),
(23, '¿Cuál de estos peces nativos habita en los ríos del Biobío?', 10, '', '2025-11-24 02:05:40.481120', '2025-11-24 02:05:40.481129', 1, 6, 30),
(24, '¿Qué pequeño roedor nativo construye nidos en los árboles?', 10, '', '2025-11-24 02:05:40.505373', '2025-11-24 02:05:40.505381', 1, 6, 30),
(25, '¿Qué serpiente no venenosa es común en la región?', 10, '', '2025-11-24 02:05:40.526453', '2025-11-24 02:05:40.526462', 1, 6, 30),
(26, '¿Cuál es el pueblo originario predominante en la Región del Biobío?', 10, '', '2025-11-24 02:05:40.560666', '2025-11-24 02:05:40.560675', 1, 7, 30),
(27, '¿Cómo se llama la autoridad tradicional mapuche?', 10, '', '2025-11-24 02:05:40.582904', '2025-11-24 02:05:40.582912', 1, 7, 30),
(28, '¿Qué significa \'Mapuche\' en mapudungun?', 10, '', '2025-11-24 02:05:40.607271', '2025-11-24 02:05:40.607283', 1, 7, 30),
(29, '¿Cuál es el instrumento musical tradicional mapuche de viento?', 10, '', '2025-11-24 02:05:40.628478', '2025-11-24 02:05:40.628486', 1, 7, 30),
(30, '¿Cómo se llama la ceremonia religiosa mapuche más importante?', 10, '', '2025-11-24 02:05:40.654803', '2025-11-24 02:05:40.654815', 1, 7, 30),
(31, '¿Qué autoridad espiritual mapuche es la encargada de realizar ceremonias?', 10, '', '2025-11-24 02:05:40.676273', '2025-11-24 02:05:40.676281', 1, 7, 30),
(32, '¿Cómo se llama la vivienda tradicional mapuche?', 10, '', '2025-11-24 02:05:40.697782', '2025-11-24 02:05:40.697790', 1, 7, 30),
(33, '¿Qué alimento tradicional mapuche se prepara con harina tostada?', 10, '', '2025-11-24 02:05:40.719560', '2025-11-24 02:05:40.719573', 1, 7, 30),
(34, '¿Cómo se llama el juego/deporte tradicional mapuche similar al hockey?', 10, '', '2025-11-24 02:05:40.743121', '2025-11-24 02:05:40.743131', 1, 7, 30),
(35, '¿Qué símbolo mapuche representa la dualidad y el equilibrio del universo?', 10, '', '2025-11-24 02:05:40.764366', '2025-11-24 02:05:40.764376', 1, 7, 30);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `quiz_respuesta`
--

CREATE TABLE `quiz_respuesta` (
  `id` bigint(20) NOT NULL,
  `fechaRespuesta` datetime(6) NOT NULL,
  `puntajeEstacion` int(11) NOT NULL,
  `aciertos` int(11) NOT NULL,
  `porcentajeExito` double NOT NULL,
  `opcion_id` bigint(20) DEFAULT NULL,
  `pregunta_id` bigint(20) NOT NULL,
  `sesion_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `quiz_sesion`
--

CREATE TABLE `quiz_sesion` (
  `id` bigint(20) NOT NULL,
  `fecha` datetime(6) NOT NULL,
  `posicion` int(11) NOT NULL,
  `usuario_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `quiz_usuario`
--

CREATE TABLE `quiz_usuario` (
  `id` bigint(20) NOT NULL,
  `nombreUsuario` varchar(100) NOT NULL,
  `fechaRegistro` datetime(6) NOT NULL,
  `puntajeTotal` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `auth_group`
--
ALTER TABLE `auth_group`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Indices de la tabla `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  ADD KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`);

--
-- Indices de la tabla `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`);

--
-- Indices de la tabla `auth_user`
--
ALTER TABLE `auth_user`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- Indices de la tabla `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  ADD KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`);

--
-- Indices de la tabla `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  ADD KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`);

--
-- Indices de la tabla `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD PRIMARY KEY (`id`),
  ADD KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  ADD KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`);

--
-- Indices de la tabla `django_content_type`
--
ALTER TABLE `django_content_type`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`);

--
-- Indices de la tabla `django_migrations`
--
ALTER TABLE `django_migrations`
  ADD PRIMARY KEY (`id`);

--
-- Indices de la tabla `django_session`
--
ALTER TABLE `django_session`
  ADD PRIMARY KEY (`session_key`),
  ADD KEY `django_session_expire_date_a5c62663` (`expire_date`);

--
-- Indices de la tabla `quiz_administrador`
--
ALTER TABLE `quiz_administrador`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `email` (`email`),
  ADD UNIQUE KEY `user_id` (`user_id`);

--
-- Indices de la tabla `quiz_estacion`
--
ALTER TABLE `quiz_estacion`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `nombre` (`nombre`);

--
-- Indices de la tabla `quiz_leaderboard`
--
ALTER TABLE `quiz_leaderboard`
  ADD PRIMARY KEY (`id`),
  ADD KEY `quiz_leaderboard_usuario_id_a562fde7_fk_quiz_usuario_id` (`usuario_id`);

--
-- Indices de la tabla `quiz_opcion`
--
ALTER TABLE `quiz_opcion`
  ADD PRIMARY KEY (`id`),
  ADD KEY `quiz_opcion_pregunta_id_3c448e94_fk_quiz_pregunta_id` (`pregunta_id`);

--
-- Indices de la tabla `quiz_pregunta`
--
ALTER TABLE `quiz_pregunta`
  ADD PRIMARY KEY (`id`),
  ADD KEY `quiz_pregunta_estacion_id_b7aef862_fk_quiz_estacion_id` (`estacion_id`);

--
-- Indices de la tabla `quiz_respuesta`
--
ALTER TABLE `quiz_respuesta`
  ADD PRIMARY KEY (`id`),
  ADD KEY `quiz_respuesta_pregunta_id_7c13610e_fk_quiz_pregunta_id` (`pregunta_id`),
  ADD KEY `quiz_respuesta_sesion_id_bdf44e40_fk_quiz_sesion_id` (`sesion_id`),
  ADD KEY `quiz_respuesta_opcion_id_918eae9d_fk_quiz_opcion_id` (`opcion_id`);

--
-- Indices de la tabla `quiz_sesion`
--
ALTER TABLE `quiz_sesion`
  ADD PRIMARY KEY (`id`),
  ADD KEY `quiz_sesion_usuario_id_56f3b78c_fk_quiz_usuario_id` (`usuario_id`);

--
-- Indices de la tabla `quiz_usuario`
--
ALTER TABLE `quiz_usuario`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `nombreUsuario` (`nombreUsuario`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `auth_group`
--
ALTER TABLE `auth_group`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `auth_permission`
--
ALTER TABLE `auth_permission`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=57;

--
-- AUTO_INCREMENT de la tabla `auth_user`
--
ALTER TABLE `auth_user`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT de la tabla `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `django_admin_log`
--
ALTER TABLE `django_admin_log`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `django_content_type`
--
ALTER TABLE `django_content_type`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=15;

--
-- AUTO_INCREMENT de la tabla `django_migrations`
--
ALTER TABLE `django_migrations`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=22;

--
-- AUTO_INCREMENT de la tabla `quiz_administrador`
--
ALTER TABLE `quiz_administrador`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT de la tabla `quiz_estacion`
--
ALTER TABLE `quiz_estacion`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT de la tabla `quiz_leaderboard`
--
ALTER TABLE `quiz_leaderboard`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=76;

--
-- AUTO_INCREMENT de la tabla `quiz_opcion`
--
ALTER TABLE `quiz_opcion`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=141;

--
-- AUTO_INCREMENT de la tabla `quiz_pregunta`
--
ALTER TABLE `quiz_pregunta`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=36;

--
-- AUTO_INCREMENT de la tabla `quiz_respuesta`
--
ALTER TABLE `quiz_respuesta`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=179;

--
-- AUTO_INCREMENT de la tabla `quiz_sesion`
--
ALTER TABLE `quiz_sesion`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=71;

--
-- AUTO_INCREMENT de la tabla `quiz_usuario`
--
ALTER TABLE `quiz_usuario`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=14;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`);

--
-- Filtros para la tabla `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`);

--
-- Filtros para la tabla `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  ADD CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Filtros para la tabla `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Filtros para la tabla `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  ADD CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Filtros para la tabla `quiz_administrador`
--
ALTER TABLE `quiz_administrador`
  ADD CONSTRAINT `quiz_administrador_user_id_25eb25a6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Filtros para la tabla `quiz_leaderboard`
--
ALTER TABLE `quiz_leaderboard`
  ADD CONSTRAINT `quiz_leaderboard_usuario_id_a562fde7_fk_quiz_usuario_id` FOREIGN KEY (`usuario_id`) REFERENCES `quiz_usuario` (`id`);

--
-- Filtros para la tabla `quiz_opcion`
--
ALTER TABLE `quiz_opcion`
  ADD CONSTRAINT `quiz_opcion_pregunta_id_3c448e94_fk_quiz_pregunta_id` FOREIGN KEY (`pregunta_id`) REFERENCES `quiz_pregunta` (`id`);

--
-- Filtros para la tabla `quiz_pregunta`
--
ALTER TABLE `quiz_pregunta`
  ADD CONSTRAINT `quiz_pregunta_estacion_id_b7aef862_fk_quiz_estacion_id` FOREIGN KEY (`estacion_id`) REFERENCES `quiz_estacion` (`id`);

--
-- Filtros para la tabla `quiz_respuesta`
--
ALTER TABLE `quiz_respuesta`
  ADD CONSTRAINT `quiz_respuesta_opcion_id_918eae9d_fk_quiz_opcion_id` FOREIGN KEY (`opcion_id`) REFERENCES `quiz_opcion` (`id`),
  ADD CONSTRAINT `quiz_respuesta_pregunta_id_7c13610e_fk_quiz_pregunta_id` FOREIGN KEY (`pregunta_id`) REFERENCES `quiz_pregunta` (`id`),
  ADD CONSTRAINT `quiz_respuesta_sesion_id_bdf44e40_fk_quiz_sesion_id` FOREIGN KEY (`sesion_id`) REFERENCES `quiz_sesion` (`id`);

--
-- Filtros para la tabla `quiz_sesion`
--
ALTER TABLE `quiz_sesion`
  ADD CONSTRAINT `quiz_sesion_usuario_id_56f3b78c_fk_quiz_usuario_id` FOREIGN KEY (`usuario_id`) REFERENCES `quiz_usuario` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
