# Rabbit R1 Local Development Environment Setup

**Document Version:** 1.0  
**Last Updated:** September 19, 2025  
**Setup Focus:** Complete Local Development Environment Configuration  

## Prerequisites

### Hardware Requirements
**Target Device Specifications:**
- **Device:** Rabbit R1 ($199 as of 2025)
- **Processor:** MediaTek Helio P35 (MT6765) or MediaTek Helio G36
- **Memory:** 4GB RAM
- **Storage:** 128GB internal storage
- **Operating System:** RabbitOS (AOSP 13-based custom fork)
- **Display:** 2.88-inch touchscreen
- **Camera:** 360-degree rotating camera

**Development Machine Requirements:**
- **Architecture:** 64-bit x86 system (Linux recommended)
- **Memory:** Minimum 16GB RAM (32GB recommended for AOSP compilation)
- **Storage:** Minimum 400GB free space for AOSP checkout and build environment
- **Operating System:** Linux-based development environment (Ubuntu 20.04+ recommended)
- **Network:** Stable internet connection for downloads and cloud integration

### Software Requirements
**Core Development Technologies:**
- **Primary Languages:** Flutter, Kotlin for native development
- **Web Technologies:** JavaScript, HTML for plugin development
- **State Management:** Riverpod (for Flutter development)
- **Platform Base:** Android Open Source Project (AOSP) 13
- **Build System:** MediaTek AOSP Board Support Package (BSP)

**Essential Development Tools:**
- **Android Studio:** Latest version with Android SDK
- **Android SDK:** API level 33 (Android 13) and related tools
- **Android Debug Bridge (ADB):** For device communication and debugging
- **Fastboot:** For bootloader operations and firmware flashing
- **Git:** Version control system for code management
- **Python 3.8+:** For build scripts and automation tools

### Knowledge Prerequisites
**Required Technical Background:**
- Android development experience (intermediate level recommended)
- Understanding of AOSP build system and Android internals
- Familiarity with command-line tools and Linux environment
- Basic understanding of AI/ML concepts and Large Action Models
- Knowledge of security best practices and secure coding

**Recommended Experience:**
- Custom ROM development or modification experience
- Bootloader unlocking and device modification experience
- JavaScript development for automation and plugin creation
- API integration and network programming experience
- Understanding of voice processing and natural language interfaces

### Security Considerations
**Critical Security Requirements:**
- Understanding of security implications of bootloader unlocking
- Knowledge of secure API key management (critical after 2024 incident)
- Awareness of privacy implications of AI processing and data handling
- Understanding of network security and encrypted communication protocols
- Familiarity with secure development practices and vulnerability assessment

## Bootloader Unlocking Process

### Official Unlocking Procedures (Available Since March 2025)
**Step 1: Developer Mode Request**
Contact Rabbit customer support through official channels:

**Required Information:**
- Full name
- Email address associated with Rabbit account
- Device IMEI number
- Device serial number (if available)
- Clear reason for requesting developer mode access
- Technical background and intended development activities

**Contact Information:**
- **Official Support:** https://www.rabbit.tech/support/about-r1
- **Request Method:** Official support ticket system
- **Response Time:** Varies (typically several business days)

**Step 2: Approval and Authorization**
Once approved by Rabbit support:
- Receive official bootloader unlock authorization
- Access to official bootloader unlock instructions
- Warning acknowledgment regarding warranty void
- Access to official R1 flashing tool and recovery procedures

**Step 3: Device Preparation**
Before proceeding with bootloader unlock:

```bash
# 1. Enable Developer Options
# Settings > About > Tap Build Number 7 times

# 2. Enable OEM Unlocking
# Settings > Developer Options > Enable OEM Unlocking

# 3. Enable USB Debugging
# Settings > Developer Options > Enable USB Debugging

# 4. Backup Device Data (CRITICAL - all data will be lost)
adb backup -all -system -shared -nosystem
```

**Step 4: Bootloader Unlock Execution**
```bash
# 1. Boot device into fastboot mode
adb reboot bootloader

# 2. Verify device connection
fastboot devices

# 3. Unlock bootloader (requires official authorization)
fastboot flashing unlock

# 4. Confirm unlock on device screen
# Follow on-screen prompts to confirm unlock

# 5. Reboot device
fastboot reboot
```

### Verification Procedures
**Confirm Successful Unlock:**
```bash
# Check bootloader status
fastboot getvar unlocked
# Should return: unlocked: yes

# Verify device access
adb devices
# Device should appear in list

# Check system properties
adb shell getprop ro.boot.verifiedbootstate
# Should return: orange (unlocked state)
```

### Troubleshooting Common Issues
**Common Problems and Solutions:**

**Issue: Device not recognized by fastboot**
```bash
# Solution: Install proper USB drivers
sudo apt-get install android-tools-adb android-tools-fastboot
# Or install MediaTek-specific drivers
```

**Issue: Unlock command fails**
```bash
# Solution: Ensure OEM unlocking is enabled
adb shell settings get global development_settings_enabled
# Should return: 1

# Verify OEM unlock setting
adb shell settings get global oem_unlock_supported
# Should return: 1
```

**Issue: Device stuck in bootloop after unlock**
```bash
# Solution: Flash recovery firmware
fastboot flash recovery recovery.img
fastboot reboot recovery
```

## Development Environment Configuration

### Android Development Tools Setup
**Install Android Studio and SDK:**
```bash
# Download Android Studio from official source
wget https://developer.android.com/studio/index.html

# Install required packages (Ubuntu/Debian)
sudo apt-get update
sudo apt-get install openjdk-11-jdk git-core gnupg flex bison     gperf build-essential zip curl zlib1g-dev gcc-multilib     g++-multilib libc6-dev-i386 lib32ncurses5-dev x11proto-core-dev     libx11-dev lib32z-dev libgl1-mesa-dev libxml2-utils xsltproc unzip

# Set up Android SDK environment
export ANDROID_HOME=$HOME/Android/Sdk
export PATH=$PATH:$ANDROID_HOME/tools:$ANDROID_HOME/platform-tools
```

**Configure ADB and Fastboot:**
```bash
# Add to ~/.bashrc or ~/.zshrc
export PATH=$PATH:$ANDROID_HOME/platform-tools

# Verify installation
adb version
fastboot --version

# Set up device permissions (Linux)
sudo usermod -a -G plugdev $USER
echo 'SUBSYSTEM=="usb", ATTR{idVendor}=="0e8d", MODE="0666", GROUP="plugdev"' |     sudo tee /etc/udev/rules.d/51-android.rules
sudo udevadm control --reload-rules
```

### AOSP Build Environment Setup
**Prepare AOSP Development Environment:**
```bash
# Create workspace directory
mkdir -p ~/rabbit-r1-dev/aosp
cd ~/rabbit-r1-dev/aosp

# Install repo tool
mkdir -p ~/.bin
PATH="${HOME}/.bin:${PATH}"
curl https://storage.googleapis.com/git-repo-downloads/repo > ~/.bin/repo
chmod a+rx ~/.bin/repo

# Initialize AOSP repository (Android 13)
repo init -u https://android.googlesource.com/platform/manifest -b android-13.0.0_r1

# Download AOSP source (requires significant time and bandwidth)
repo sync -j$(nproc)
```

**MediaTek BSP Configuration:**
```bash
# Download MediaTek MT6765 BSP (if available)
# Note: May require MediaTek developer account and NDA

# Set up build environment
source build/envsetup.sh

# Configure for MediaTek MT6765
lunch aosp_mt6765-userdebug

# Build AOSP (requires significant time and resources)
make -j$(nproc)
```

### Custom ROM Installation Procedures
**Install LineageOS (Community Verified):**
```bash
# Download LineageOS for MT6765 (if available)
wget https://download.lineageos.org/mt6765

# Boot into fastboot mode
adb reboot bootloader

# Flash custom recovery (TWRP recommended)
fastboot flash recovery twrp-mt6765.img
fastboot boot twrp-mt6765.img

# In TWRP recovery:
# 1. Wipe > Advanced Wipe > Select System, Data, Cache
# 2. Install > Select LineageOS zip file
# 3. Reboot System
```

**Install Stock Android:**
```bash
# Download Generic System Image (GSI) for ARM64
wget https://developer.android.com/topic/generic-system-image/releases

# Flash GSI
fastboot flash system system.img
fastboot -w
fastboot reboot
```

### Community Tool Installation
**Install awesome-rabbit-r1 Tools:**
```bash
# Clone community resource repository
git clone https://github.com/community/awesome-rabbit-r1.git
cd awesome-rabbit-r1

# Install community tools
./install-tools.sh

# Set up development environment
./setup-dev-env.sh
```

**Install Rabbit-R1 Modification Tools:**
```bash
# Clone modification tools repository
git clone https://github.com/community/rabbit-r1-tools.git
cd rabbit-r1-tools

# Install launcher modifications
./install-launcher-mods.sh

# Apply system tweaks
./apply-system-tweaks.sh
```

## Testing and Validation

### Environment Verification Procedures
**Verify Development Environment:**
```bash
# Test ADB connection
adb devices
# Should show connected R1 device

# Test fastboot access
adb reboot bootloader
fastboot devices
# Should show device in fastboot mode

# Test system access
adb shell
# Should provide shell access to device

# Verify root access (if rooted)
adb shell su
# Should provide root shell access
```

**Validate Custom ROM Installation:**
```bash
# Check Android version
adb shell getprop ro.build.version.release

# Verify system properties
adb shell getprop ro.product.model
adb shell getprop ro.build.fingerprint

# Test basic functionality
adb shell input tap 100 100  # Test touch input
adb shell input keyevent 3   # Test home button
```

### Basic Functionality Testing
**Test Core Device Functions:**
```bash
# Test camera functionality
adb shell am start -a android.media.action.IMAGE_CAPTURE

# Test audio recording
adb shell am start -a android.provider.MediaStore.RECORD_SOUND

# Test network connectivity
adb shell ping -c 3 8.8.8.8

# Test storage access
adb shell ls -la /sdcard/
```

**Test Development Tools:**
```bash
# Test JavaScript execution (if supported)
adb shell am start -a android.intent.action.VIEW     -d "javascript:alert('Test')"

# Test web view functionality
adb shell am start -a android.intent.action.VIEW     -d "https://www.google.com"
```

### Community Resource Validation
**Verify Community Tools:**
```bash
# Test awesome-rabbit-r1 tools
./test-community-tools.sh

# Validate modification tools
./validate-modifications.sh

# Check community ROM compatibility
./check-rom-compatibility.sh
```

### Security Configuration Verification
**Security Assessment:**
```bash
# Check bootloader status
fastboot getvar unlocked

# Verify SELinux status
adb shell getenforce
# Should return: Enforcing (for security)

# Check system integrity
adb shell getprop ro.boot.veritymode

# Validate security patches
adb shell getprop ro.build.version.security_patch
```

## Troubleshooting Guide

### Common Setup Issues and Solutions

**Issue: Bootloader unlock fails**
```bash
# Solution 1: Verify OEM unlock is enabled
adb shell settings get global oem_unlock_supported

# Solution 2: Check developer options
adb shell settings get global development_settings_enabled

# Solution 3: Ensure proper USB connection
lsusb | grep -i mediatek
```

**Issue: Custom ROM installation fails**
```bash
# Solution 1: Verify recovery installation
fastboot flash recovery recovery.img
fastboot boot recovery.img

# Solution 2: Check partition compatibility
fastboot getvar partition-type:system

# Solution 3: Use proper ROM for device variant
fastboot getvar product
```

**Issue: Device won't boot after modification**
```bash
# Solution 1: Boot into recovery mode
# Hold Volume Up + Power during boot

# Solution 2: Flash stock firmware
fastboot flash system stock-system.img
fastboot flash boot stock-boot.img
fastboot -w
fastboot reboot

# Solution 3: Use official R1 flashing tool
./rabbit-r1-flash-tool --restore-stock
```

### Community Support Resources
**Primary Support Channels:**
- **awesome-rabbit-r1 GitHub:** Comprehensive community resources and documentation
- **XDA Forums:** Active development community discussions and troubleshooting
- **Reddit r/Rabbitr1:** Community support and general discussions
- **Official Rabbit Support:** Limited support for modified devices

**Community Documentation:**
- Community-maintained setup guides and tutorials
- Troubleshooting wikis and knowledge bases
- Video tutorials and step-by-step guides
- Developer forums and technical discussions

### Alternative Approaches and Workarounds
**Alternative Development Paths:**
1. **"Teach Mode" Development:** No-code approach using built-in AI training
2. **Web-based Development:** JavaScript and HTML plugin development
3. **Cloud Development:** Using cloud-based development and testing environments
4. **Emulation Development:** Using Android emulators for initial development

**Workaround Solutions:**
- Use Android emulator for initial development and testing
- Develop on standard Android device and port to R1
- Use cloud-based testing services for compatibility validation
- Leverage community-developed testing frameworks and tools

### Recovery Procedures
**Complete Device Recovery:**
```bash
# Method 1: Official R1 flashing tool
./rabbit-r1-flash-tool --factory-reset

# Method 2: Fastboot recovery
fastboot erase userdata
fastboot erase cache
fastboot flash system stock-system.img
fastboot flash boot stock-boot.img
fastboot reboot

# Method 3: Recovery mode restoration
# Boot into recovery mode and select "Factory Reset"
```

**Data Recovery:**
```bash
# Recover user data (if possible)
adb pull /sdcard/ ./backup/

# Recover application data
adb backup -all -system -shared -nosystem

# Restore from backup
adb restore backup.ab
```

## Conclusion

Setting up a local development environment for Rabbit R1 requires careful preparation, understanding of Android development tools, and awareness of security implications. The official bootloader unlocking support since March 2025 has made advanced development more accessible, while the active community provides valuable resources and support.

Success in local environment setup depends on following proper procedures, maintaining security best practices, and actively engaging with the development community. The combination of official tools, community resources, and alternative development approaches provides multiple pathways for creating innovative Rabbit R1 applications and modifications.

Developers should approach the setup process methodically, ensuring proper backups and understanding of recovery procedures before making any system modifications. The evolving ecosystem continues to provide new tools and resources, making Rabbit R1 development increasingly accessible to developers with appropriate technical background and commitment to security best practices.

---

**Setup Resources:**
- **Official Support:** https://www.rabbit.tech/support/about-r1
- **Community Resources:** awesome-rabbit-r1 GitHub repository
- **Development Tools:** Android Studio, AOSP build environment
- **Community Forums:** XDA Forums, Reddit r/Rabbitr1
- **Recovery Tools:** Official R1 flashing tool and community recovery solutions
