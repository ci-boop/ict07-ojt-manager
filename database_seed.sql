-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Nov 30, 2026 at 05:15 PM
-- Server version: 10.6.28-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `ojt_manager_db`
--

-- --------------------------------------------------------

--
-- Table structure for table `app_user`
--

CREATE TABLE `app_user` (
  `id` bigint(20) NOT NULL,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  `email` varchar(254) NOT NULL,
  `role` varchar(10) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

--
-- Dumping data for table `app_user`
--

INSERT INTO `app_user` (`id`, `password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `is_staff`, `is_active`, `date_joined`, `email`, `role`) VALUES
(1, 'pbkdf2_sha256$870000$ijG1C8HktPdyFPENx1G1gJ$mCSkuz03Qe+ELCFxGzR2VpvgVz3wiQ7D43KIMFjoTWM=', NULL, 0, 'mentor1', 'Prof. Ryan', 'Gonzaga', 0, 1, '2026-11-30 16:12:14.488291', 'mentor1@university.edu.ph', 'MENTOR'),
(2, 'pbkdf2_sha256$870000$FUhB9J3qWGYowkrcUAnnrS$PcDIZOtMcSd5+cn2mmL6aZObeEZT5o1vsDbTgJj1UX0=', NULL, 0, 'student1', 'Cloyd Ian', 'Villanueva', 0, 1, '2026-11-30 16:12:15.531511', 'student1@university.edu.ph', 'STUDENT'),
(3, 'pbkdf2_sha256$870000$qdvraLMY14muxcb9B00OWY$8QhaJgb5ELnBUeEQTl1a3ZuMohP483N5lEOHM3TzPlI=', NULL, 0, 'student2', 'Charlotte', 'Carmona', 0, 1, '2026-11-30 16:12:16.529410', 'student2@university.edu.ph', 'STUDENT'),
(4, 'pbkdf2_sha256$870000$3eissnet0aofR1ir5aA5SQ$Gn1+IsbsqJng3XbA8epioMdnFD/mq/yVaXghKI9hbH0=', NULL, 0, 'student3', 'Carmela', 'Isabella', 0, 1, '2026-11-30 16:12:17.868207', 'student3@university.edu.ph', 'STUDENT');

-- --------------------------------------------------------

--
-- Table structure for table `app_user_groups`
--

CREATE TABLE `app_user_groups` (
  `id` bigint(20) NOT NULL,
  `user_id` bigint(20) NOT NULL,
  `group_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

-- --------------------------------------------------------

--
-- Table structure for table `app_user_user_permissions`
--

CREATE TABLE `app_user_user_permissions` (
  `id` bigint(20) NOT NULL,
  `user_id` bigint(20) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_group`
--

CREATE TABLE `auth_group` (
  `id` int(11) NOT NULL,
  `name` varchar(150) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_group_permissions`
--

CREATE TABLE `auth_group_permissions` (
  `id` bigint(20) NOT NULL,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_permission`
--

CREATE TABLE `auth_permission` (
  `id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

--
-- Dumping data for table `auth_permission`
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
(13, 'Can add content type', 4, 'add_contenttype'),
(14, 'Can change content type', 4, 'change_contenttype'),
(15, 'Can delete content type', 4, 'delete_contenttype'),
(16, 'Can view content type', 4, 'view_contenttype'),
(17, 'Can add session', 5, 'add_session'),
(18, 'Can change session', 5, 'change_session'),
(19, 'Can delete session', 5, 'delete_session'),
(20, 'Can view session', 5, 'view_session'),
(21, 'Can add user', 6, 'add_user'),
(22, 'Can change user', 6, 'change_user'),
(23, 'Can delete user', 6, 'delete_user'),
(24, 'Can view user', 6, 'view_user'),
(25, 'Can add intern profile', 7, 'add_internprofile'),
(26, 'Can change intern profile', 7, 'change_internprofile'),
(27, 'Can delete intern profile', 7, 'delete_internprofile'),
(28, 'Can view intern profile', 7, 'view_internprofile'),
(29, 'Can add daily log', 8, 'add_dailylog'),
(30, 'Can change daily log', 8, 'change_dailylog'),
(31, 'Can delete daily log', 8, 'delete_dailylog'),
(32, 'Can view daily log', 8, 'view_dailylog'),
(33, 'Can add weekly report', 9, 'add_weeklyreport'),
(34, 'Can change weekly report', 9, 'change_weeklyreport'),
(35, 'Can delete weekly report', 9, 'delete_weeklyreport'),
(36, 'Can view weekly report', 9, 'view_weeklyreport'),
(37, 'Can add security audit log', 10, 'add_securityauditlog'),
(38, 'Can change security audit log', 10, 'change_securityauditlog'),
(39, 'Can delete security audit log', 10, 'delete_securityauditlog'),
(40, 'Can view security audit log', 10, 'view_securityauditlog');

-- --------------------------------------------------------

--
-- Table structure for table `daily_logs`
--

CREATE TABLE `daily_logs` (
  `id` bigint(20) NOT NULL,
  `log_date` date NOT NULL,
  `time_in` time(6) NOT NULL,
  `time_out` time(6) DEFAULT NULL,
  `rendered_hours` decimal(5,2) NOT NULL,
  `task_description` longtext NOT NULL,
  `status` varchar(10) NOT NULL,
  `mentor_remarks` varchar(255) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `intern_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

--
-- Dumping data for table `daily_logs`
--

INSERT INTO `daily_logs` (`id`, `log_date`, `time_in`, `time_out`, `rendered_hours`, `task_description`, `status`, `mentor_remarks`, `created_at`, `intern_id`) VALUES
(1, '2026-11-20', '08:00:00.000000', '17:00:00.000000', 80.00, 'Sprint 1: Workstation provisioning, network diagnostics, and ticket resolution.', 'APPROVED', 'Verified against company DTR.', '2026-11-30 16:12:16.516586', 1),
(2, '2026-11-23', '08:00:00.000000', '17:00:00.000000', 88.00, 'Sprint 2: Workstation provisioning, network diagnostics, and ticket resolution.', 'APPROVED', 'Verified against company DTR.', '2026-11-30 16:12:16.519739', 1),
(3, '2026-11-30', '08:00:00.000000', '17:00:00.000000', 8.00, 'Configured database backup scripts and updated internal asset inventory.', 'PENDING', '', '2026-11-30 16:12:16.520968', 1),
(4, '2026-11-20', '08:00:00.000000', '17:00:00.000000', 40.00, 'Sprint 1: Workstation provisioning, network diagnostics, and ticket resolution.', 'APPROVED', 'Verified against company DTR.', '2026-11-30 16:12:17.854717', 2),
(5, '2026-11-23', '08:00:00.000000', '17:00:00.000000', 32.00, 'Sprint 2: Workstation provisioning, network diagnostics, and ticket resolution.', 'APPROVED', 'Verified against company DTR.', '2026-11-30 16:12:17.854717', 2),
(6, '2026-11-30', '08:00:00.000000', '17:00:00.000000', 8.00, 'Configured database backup scripts and updated internal asset inventory.', 'PENDING', '', '2026-11-30 16:12:17.854717', 2),
(7, '2026-11-20', '08:00:00.000000', '17:00:00.000000', 130.00, 'Sprint 1: Workstation provisioning, network diagnostics, and ticket resolution.', 'APPROVED', 'Verified against company DTR.', '2026-11-30 16:12:18.833553', 3),
(8, '2026-11-23', '08:00:00.000000', '17:00:00.000000', 130.00, 'Sprint 2: Workstation provisioning, network diagnostics, and ticket resolution.', 'APPROVED', 'Verified against company DTR.', '2026-11-30 16:12:18.833553', 3),
(9, '2026-11-30', '08:00:00.000000', '17:00:00.000000', 8.00, 'Configured database backup scripts and updated internal asset inventory.', 'PENDING', '', '2026-11-30 16:12:18.833553', 3);

-- --------------------------------------------------------

--
-- Table structure for table `django_admin_log`
--

CREATE TABLE `django_admin_log` (
  `id` int(11) NOT NULL,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext DEFAULT NULL,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint(5) UNSIGNED NOT NULL CHECK (`action_flag` >= 0),
  `change_message` longtext NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

-- --------------------------------------------------------

--
-- Table structure for table `django_content_type`
--

CREATE TABLE `django_content_type` (
  `id` int(11) NOT NULL,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

--
-- Dumping data for table `django_content_type`
--

INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES
(1, 'admin', 'logentry'),
(8, 'app', 'dailylog'),
(7, 'app', 'internprofile'),
(10, 'app', 'securityauditlog'),
(6, 'app', 'user'),
(9, 'app', 'weeklyreport'),
(3, 'auth', 'group'),
(2, 'auth', 'permission'),
(4, 'contenttypes', 'contenttype'),
(5, 'sessions', 'session');

-- --------------------------------------------------------

--
-- Table structure for table `django_migrations`
--

CREATE TABLE `django_migrations` (
  `id` bigint(20) NOT NULL,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

--
-- Dumping data for table `django_migrations`
--

INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES
(1, 'contenttypes', '0001_initial', '2026-11-30 15:06:48.299290'),
(2, 'contenttypes', '0002_remove_content_type_name', '2026-11-30 15:06:48.324466'),
(3, 'auth', '0001_initial', '2026-11-30 15:06:48.398844'),
(4, 'auth', '0002_alter_permission_name_max_length', '2026-11-30 15:06:48.406784'),
(5, 'auth', '0003_alter_user_email_max_length', '2026-11-30 15:06:48.414998'),
(6, 'auth', '0004_alter_user_username_opts', '2026-11-30 15:06:48.421900'),
(7, 'auth', '0005_alter_user_last_login_null', '2026-11-30 15:06:48.445947'),
(8, 'auth', '0006_require_contenttypes_0002', '2026-11-30 15:06:48.446871'),
(9, 'auth', '0007_alter_validators_add_error_messages', '2026-11-30 15:06:48.453763'),
(10, 'auth', '0008_alter_user_username_max_length', '2026-11-30 15:06:48.456719'),
(11, 'auth', '0009_alter_user_last_name_max_length', '2026-11-30 15:06:48.467061'),
(12, 'auth', '0010_alter_group_name_max_length', '2026-11-30 15:06:48.477498'),
(13, 'auth', '0011_update_proxy_permissions', '2026-11-30 15:06:48.483969'),
(14, 'auth', '0012_alter_user_first_name_max_length', '2026-11-30 15:06:48.489372'),
(15, 'app', '0001_initial', '2026-11-30 15:06:48.720446'),
(16, 'admin', '0001_initial', '2026-11-30 15:06:48.755833'),
(17, 'admin', '0002_logentry_remove_auto_add', '2026-11-30 15:06:48.773946'),
(18, 'admin', '0003_logentry_add_action_flag_choices', '2026-11-30 15:06:48.785587'),
(19, 'sessions', '0001_initial', '2026-11-30 15:06:48.797784');

-- --------------------------------------------------------

--
-- Table structure for table `django_session`
--

CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

-- --------------------------------------------------------

--
-- Table structure for table `intern_profiles`
--

CREATE TABLE `intern_profiles` (
  `id` bigint(20) NOT NULL,
  `student_id_number` varchar(32) NOT NULL,
  `company_name` varchar(150) NOT NULL,
  `department` varchar(100) NOT NULL,
  `required_hours` decimal(6,2) NOT NULL,
  `start_date` date NOT NULL,
  `mentor_id` bigint(20) NOT NULL,
  `user_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

--
-- Dumping data for table `intern_profiles`
--

INSERT INTO `intern_profiles` (`id`, `student_id_number`, `company_name`, `department`, `required_hours`, `start_date`, `mentor_id`, `user_id`) VALUES
(1, '2023-00412', 'VXI Global Solutions', 'IT Infrastructure & Support', 260.00, '2026-10-17', 1, 2),
(2, '2023-00419', 'VXI Global Solutions', 'Systems Administration', 260.00, '2026-10-17', 1, 3),
(3, '2023-00425', 'Davao Tech Hub Inc.', 'Web & Database Engineering', 260.00, '2026-10-17', 1, 4);

-- --------------------------------------------------------

--
-- Table structure for table `security_audit_logs`
--

CREATE TABLE `security_audit_logs` (
  `id` bigint(20) NOT NULL,
  `ip_address` char(39) NOT NULL,
  `action` varchar(255) NOT NULL,
  `endpoint` varchar(255) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `user_id` bigint(20) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

-- --------------------------------------------------------

--
-- Table structure for table `weekly_reports`
--

CREATE TABLE `weekly_reports` (
  `id` bigint(20) NOT NULL,
  `week_number` int(10) UNSIGNED NOT NULL CHECK (`week_number` >= 0),
  `pdf_file` varchar(100) NOT NULL,
  `uploaded_at` datetime(6) NOT NULL,
  `milestone_grade` decimal(5,2) DEFAULT NULL,
  `feedback` longtext NOT NULL,
  `intern_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

--
-- Dumping data for table `weekly_reports`
--

INSERT INTO `weekly_reports` (`id`, `week_number`, `pdf_file`, `uploaded_at`, `milestone_grade`, `feedback`, `intern_id`) VALUES
(1, 1, 'weekly_reports/2026/12/student1_week1_69fsi6F.pdf', '2026-11-30 16:12:16.521849', 94.50, 'Well-structured weekly technical summary.', 1),
(2, 1, 'weekly_reports/2026/12/student2_week1_W0xG6oI.pdf', '2026-11-30 16:12:17.861359', NULL, '', 2),
(3, 1, 'weekly_reports/2026/12/student3_week1_caPu9qV.pdf', '2026-11-30 16:12:18.845268', NULL, '', 3);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `app_user`
--
ALTER TABLE `app_user`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`),
  ADD UNIQUE KEY `email` (`email`),
  ADD KEY `app_user_role_552f63a7` (`role`);

--
-- Indexes for table `app_user_groups`
--
ALTER TABLE `app_user_groups`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `app_user_groups_user_id_group_id_73b8e940_uniq` (`user_id`,`group_id`),
  ADD KEY `app_user_groups_group_id_e774d92c_fk_auth_group_id` (`group_id`);

--
-- Indexes for table `app_user_user_permissions`
--
ALTER TABLE `app_user_user_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `app_user_user_permissions_user_id_permission_id_7c8316ce_uniq` (`user_id`,`permission_id`),
  ADD KEY `app_user_user_permis_permission_id_4ef8e133_fk_auth_perm` (`permission_id`);

--
-- Indexes for table `auth_group`
--
ALTER TABLE `auth_group`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Indexes for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  ADD KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`);

--
-- Indexes for table `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`);

--
-- Indexes for table `daily_logs`
--
ALTER TABLE `daily_logs`
  ADD PRIMARY KEY (`id`),
  ADD KEY `daily_logs_log_date_e4109159` (`log_date`),
  ADD KEY `daily_logs_status_b5e5b8fe` (`status`),
  ADD KEY `daily_logs_intern__0c2677_idx` (`intern_id`,`status`);

--
-- Indexes for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD PRIMARY KEY (`id`),
  ADD KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  ADD KEY `django_admin_log_user_id_c564eba6_fk_app_user_id` (`user_id`);

--
-- Indexes for table `django_content_type`
--
ALTER TABLE `django_content_type`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`);

--
-- Indexes for table `django_migrations`
--
ALTER TABLE `django_migrations`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `django_session`
--
ALTER TABLE `django_session`
  ADD PRIMARY KEY (`session_key`),
  ADD KEY `django_session_expire_date_a5c62663` (`expire_date`);

--
-- Indexes for table `intern_profiles`
--
ALTER TABLE `intern_profiles`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `student_id_number` (`student_id_number`),
  ADD UNIQUE KEY `user_id` (`user_id`),
  ADD KEY `intern_profiles_mentor_id_c5d8d40a_fk_app_user_id` (`mentor_id`);

--
-- Indexes for table `security_audit_logs`
--
ALTER TABLE `security_audit_logs`
  ADD PRIMARY KEY (`id`),
  ADD KEY `security_audit_logs_user_id_4e796a42_fk_app_user_id` (`user_id`),
  ADD KEY `security_audit_logs_created_at_de4ee701` (`created_at`);

--
-- Indexes for table `weekly_reports`
--
ALTER TABLE `weekly_reports`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `unique_intern_week_report` (`intern_id`,`week_number`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `app_user`
--
ALTER TABLE `app_user`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `app_user_groups`
--
ALTER TABLE `app_user_groups`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `app_user_user_permissions`
--
ALTER TABLE `app_user_user_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_group`
--
ALTER TABLE `auth_group`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_permission`
--
ALTER TABLE `auth_permission`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=41;

--
-- AUTO_INCREMENT for table `daily_logs`
--
ALTER TABLE `daily_logs`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=10;

--
-- AUTO_INCREMENT for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `django_content_type`
--
ALTER TABLE `django_content_type`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT for table `django_migrations`
--
ALTER TABLE `django_migrations`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=20;

--
-- AUTO_INCREMENT for table `intern_profiles`
--
ALTER TABLE `intern_profiles`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `security_audit_logs`
--
ALTER TABLE `security_audit_logs`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `weekly_reports`
--
ALTER TABLE `weekly_reports`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `app_user_groups`
--
ALTER TABLE `app_user_groups`
  ADD CONSTRAINT `app_user_groups_group_id_e774d92c_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  ADD CONSTRAINT `app_user_groups_user_id_e6f878f6_fk_app_user_id` FOREIGN KEY (`user_id`) REFERENCES `app_user` (`id`);

--
-- Constraints for table `app_user_user_permissions`
--
ALTER TABLE `app_user_user_permissions`
  ADD CONSTRAINT `app_user_user_permis_permission_id_4ef8e133_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `app_user_user_permissions_user_id_24780b52_fk_app_user_id` FOREIGN KEY (`user_id`) REFERENCES `app_user` (`id`);

--
-- Constraints for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`);

--
-- Constraints for table `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`);

--
-- Constraints for table `daily_logs`
--
ALTER TABLE `daily_logs`
  ADD CONSTRAINT `daily_logs_intern_id_964affde_fk_intern_profiles_id` FOREIGN KEY (`intern_id`) REFERENCES `intern_profiles` (`id`);

--
-- Constraints for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  ADD CONSTRAINT `django_admin_log_user_id_c564eba6_fk_app_user_id` FOREIGN KEY (`user_id`) REFERENCES `app_user` (`id`);

--
-- Constraints for table `intern_profiles`
--
ALTER TABLE `intern_profiles`
  ADD CONSTRAINT `intern_profiles_mentor_id_c5d8d40a_fk_app_user_id` FOREIGN KEY (`mentor_id`) REFERENCES `app_user` (`id`),
  ADD CONSTRAINT `intern_profiles_user_id_ff1d0f0d_fk_app_user_id` FOREIGN KEY (`user_id`) REFERENCES `app_user` (`id`);

--
-- Constraints for table `security_audit_logs`
--
ALTER TABLE `security_audit_logs`
  ADD CONSTRAINT `security_audit_logs_user_id_4e796a42_fk_app_user_id` FOREIGN KEY (`user_id`) REFERENCES `app_user` (`id`);

--
-- Constraints for table `weekly_reports`
--
ALTER TABLE `weekly_reports`
  ADD CONSTRAINT `weekly_reports_intern_id_01d94dfa_fk_intern_profiles_id` FOREIGN KEY (`intern_id`) REFERENCES `intern_profiles` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
