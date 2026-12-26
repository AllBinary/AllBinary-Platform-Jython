# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.logic.system.hardware.linux

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.logic.system.hardware.HardwareInterface import HardwareInterface


class LinuxHardware(HardwareInterface):
    

    def __init__(self):
        pass
    

    @java_hints(index="int")
    def getMultimedia(self, index):
        from ab.org.allbinary.logic.system.hardware.components.interfaces.MediaInterface import MediaInterface
        raise RuntimeError()
    

    @java_hints(index="int")
    def getBridge(self, index):
        from ab.org.allbinary.logic.system.hardware.components.interfaces.BridgeInterface import BridgeInterface
        raise RuntimeError()
    

    @java_hints(index="int")
    def getCpu(self, index):
        from ab.org.allbinary.logic.system.hardware.components.interfaces.CpuInterface import CpuInterface
        raise RuntimeError()
    

    @java_hints(index="int")
    def getEthernet(self, index):
        from ab.org.allbinary.logic.system.hardware.components.interfaces.EthernetInterface import EthernetInterface
        raise RuntimeError()
    

    @java_hints(index="int")
    def getFireWire(self, index):
        from ab.org.allbinary.logic.system.hardware.components.interfaces.FireWireInterface import FireWireInterface
        raise RuntimeError()
    

    @java_hints(index="int")
    def getHardDriveController(self, index):
        from ab.org.allbinary.logic.system.hardware.components.interfaces.HardDriveControllerInterface import HardDriveControllerInterface
        raise RuntimeError()
    

    @java_hints(index="int")
    def getHardDrive(self, index):
        from ab.org.allbinary.logic.system.hardware.components.interfaces.HardDriveInterface import HardDriveInterface
        raise RuntimeError()
    

    @java_hints(index="int")
    def getMachineAccessControlAddress(self, index):
        from ab.org.allbinary.logic.system.hardware.components.interfaces.MachineAccessControlAddressInterface import MachineAccessControlAddressInterface
        raise RuntimeError()
    

    @java_hints(index="int")
    def getMonitor(self, index):
        from ab.org.allbinary.logic.system.hardware.components.interfaces.MonitorInterface import MonitorInterface
        raise RuntimeError()
    

    @java_hints(index="int")
    def getUsb(self, index):
        from ab.org.allbinary.logic.system.hardware.components.interfaces.UsbInterface import UsbInterface
        raise RuntimeError()
    

    @java_hints(index="int")
    def getVideo(self, index):
        from ab.org.allbinary.logic.system.hardware.components.interfaces.VideoInterface import VideoInterface
        raise RuntimeError()
    

    @java_hints(index="int")
    def getComponent(self, index):
        from ab.org.allbinary.logic.system.hardware.components.interfaces.HardwareComponentInterface import HardwareComponentInterface
        raise RuntimeError()
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return StringUtil.getInstance().EMPTY_STRING

    def __str__(self):
        return self.toString()
    

    @java_hints(hardwareInterface="HardwareInterface")
    def compareTo(self, hardwareInterface):
        return True
    

    @java_hints(hardwareInterface="HardwareInterface")
    def difference(self, hardwareInterface):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        return StdUtil.getInstance().NULL_TABLE
    

    @java_hints(nextLine="str")
    def isNextHardware(self, nextLine):
        return False
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.system.hardware.components.interfaces.BridgeInterface import BridgeInterface
# from org.allbinary.logic.system.hardware.components.interfaces.CpuInterface import CpuInterface
# from org.allbinary.logic.system.hardware.components.interfaces.EthernetInterface import EthernetInterface
# from org.allbinary.logic.system.hardware.components.interfaces.FireWireInterface import FireWireInterface
# from org.allbinary.logic.system.hardware.components.interfaces.HardDriveControllerInterface import HardDriveControllerInterface
# from org.allbinary.logic.system.hardware.components.interfaces.HardDriveInterface import HardDriveInterface
# from org.allbinary.logic.system.hardware.components.interfaces.HardwareComponentInterface import HardwareComponentInterface
# from org.allbinary.logic.system.hardware.components.interfaces.MachineAccessControlAddressInterface import MachineAccessControlAddressInterface
# from org.allbinary.logic.system.hardware.components.interfaces.MediaInterface import MediaInterface
# from org.allbinary.logic.system.hardware.components.interfaces.MonitorInterface import MonitorInterface
# from org.allbinary.logic.system.hardware.components.interfaces.UsbInterface import UsbInterface
# from org.allbinary.logic.system.hardware.components.interfaces.VideoInterface import VideoInterface
# from org.allbinary.util.ABHashtable import ABHashtable


