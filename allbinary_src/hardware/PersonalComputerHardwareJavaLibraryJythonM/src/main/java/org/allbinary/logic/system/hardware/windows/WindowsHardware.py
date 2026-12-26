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
# package org.allbinary.logic.system.hardware.windows

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.org.allbinary.logic.system.hardware.HardwareInterface import HardwareInterface


class WindowsHardware(HardwareInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.system.hardware.components.ComponentFactory import ComponentFactory
        if "componentInterfaceVector" not in vars(self): self.componentInterfaceVector = None
        if "videoInterfaceVector" not in vars(self): self.videoInterfaceVector = None
        if "hardDriveControllerInterfaceVector" not in vars(self): self.hardDriveControllerInterfaceVector = None
        if "cpuInterfaceVector" not in vars(self): self.cpuInterfaceVector = None
        if "usbInterfaceVector" not in vars(self): self.usbInterfaceVector = None
        if "ethernetInterfaceVector" not in vars(self): self.ethernetInterfaceVector = None
        if "multimediaInterfaceVector" not in vars(self): self.multimediaInterfaceVector = None
        if "fireWireInterfaceVector" not in vars(self): self.fireWireInterfaceVector = None
        if "bridgeInterfaceVector" not in vars(self): self.bridgeInterfaceVector = None
        if "hardDriveInterfaceVector" not in vars(self): self.hardDriveInterfaceVector = None
        if "macInterfaceVector" not in vars(self): self.macInterfaceVector = None
        if "monitorInterfaceVector" not in vars(self): self.monitorInterfaceVector = None
        self.NAME = "Windows Hardware Profile"
        self.MINHARDWARE = 0
        self.componentFactory = ComponentFactory.getInstance()
    

    def __init__(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        WindowsHardware._init_fields(self)
        try:
            self.componentInterfaceVector = BasicArrayListD()
            self.videoInterfaceVector = BasicArrayListD()
            self.hardDriveControllerInterfaceVector = BasicArrayListD()
            self.cpuInterfaceVector = BasicArrayListD()
            self.usbInterfaceVector = BasicArrayListD()
            self.ethernetInterfaceVector = BasicArrayListD()
            self.multimediaInterfaceVector = BasicArrayListD()
            self.fireWireInterfaceVector = BasicArrayListD()
            self.bridgeInterfaceVector = BasicArrayListD()
            self.hardDriveInterfaceVector = BasicArrayListD()
            self.macInterfaceVector = BasicArrayListD()
            self.monitorInterfaceVector = BasicArrayListD()
            if self.componentInterfaceVector.size() < self.MINHARDWARE:
                raise Exception("Not Enough Data For A Valid License On Windows")
        except Exception as e:
            raise e
    

    @java_hints(component="str")
    def getComponentType(self, component):
        if component.find(unicode(self.componentFactory.ETHERNET)) >= 0:
            return unicode(self.componentFactory.ETHERNET)
        elif component.find(unicode(self.componentFactory.BRIDGE)) >= 0:
            return unicode(self.componentFactory.BRIDGE)
        elif component.find(unicode(self.componentFactory.IDE)) >= 0:
            return unicode(self.componentFactory.IDE)
        elif component.find(unicode(self.componentFactory.MULTIMEDIA)) >= 0:
            return unicode(self.componentFactory.MULTIMEDIA)
        elif component.find(unicode(self.componentFactory.SCSI)) >= 0:
            return unicode(self.componentFactory.SCSI)
        elif component.find(unicode(self.componentFactory.USB)) >= 0:
            return unicode(self.componentFactory.USB)
        elif component.find(unicode(self.componentFactory.VGA)) >= 0:
            return unicode(self.componentFactory.VGA)
        else:
            return None
    

    @java_hints(index="int")
    def getMultimedia(self, index):
        from ab.org.allbinary.logic.system.hardware.components.interfaces.MediaInterface import MediaInterface
        return self.multimediaInterfaceVector.get(index)
    

    @java_hints(index="int")
    def getBridge(self, index):
        from ab.org.allbinary.logic.system.hardware.components.interfaces.BridgeInterface import BridgeInterface
        return self.bridgeInterfaceVector.get(index)
    

    @java_hints(index="int")
    def getCpu(self, index):
        from ab.org.allbinary.logic.system.hardware.components.interfaces.CpuInterface import CpuInterface
        return self.cpuInterfaceVector.get(index)
    

    @java_hints(index="int")
    def getEthernet(self, index):
        from ab.org.allbinary.logic.system.hardware.components.interfaces.EthernetInterface import EthernetInterface
        return self.ethernetInterfaceVector.get(index)
    

    @java_hints(index="int")
    def getFireWire(self, index):
        from ab.org.allbinary.logic.system.hardware.components.interfaces.FireWireInterface import FireWireInterface
        return self.fireWireInterfaceVector.get(index)
    

    @java_hints(index="int")
    def getHardDriveController(self, index):
        from ab.org.allbinary.logic.system.hardware.components.interfaces.HardDriveControllerInterface import HardDriveControllerInterface
        return self.hardDriveControllerInterfaceVector.get(index)
    

    @java_hints(index="int")
    def getHardDrive(self, index):
        from ab.org.allbinary.logic.system.hardware.components.interfaces.HardDriveInterface import HardDriveInterface
        return self.hardDriveInterfaceVector.get(index)
    

    @java_hints(index="int")
    def getMachineAccessControlAddress(self, index):
        from ab.org.allbinary.logic.system.hardware.components.interfaces.MachineAccessControlAddressInterface import MachineAccessControlAddressInterface
        return self.macInterfaceVector.get(index)
    

    @java_hints(index="int")
    def getMonitor(self, index):
        from ab.org.allbinary.logic.system.hardware.components.interfaces.MonitorInterface import MonitorInterface
        return self.monitorInterfaceVector.get(index)
    

    @java_hints(index="int")
    def getUsb(self, index):
        from ab.org.allbinary.logic.system.hardware.components.interfaces.UsbInterface import UsbInterface
        return self.usbInterfaceVector.get(index)
    

    @java_hints(index="int")
    def getVideo(self, index):
        from ab.org.allbinary.logic.system.hardware.components.interfaces.VideoInterface import VideoInterface
        return self.videoInterfaceVector.get(index)
    

    @java_hints(index="int")
    def getComponent(self, index):
        from ab.org.allbinary.logic.system.hardware.components.interfaces.HardwareComponentInterface import HardwareComponentInterface
        return self.componentInterfaceVector.get(index)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.hardware.components.interfaces.HardwareComponentInterface import HardwareComponentInterface
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        hardwareBuffer = StringMaker()
        size = self.componentInterfaceVector.size()
        for index in range(0, size):
            componentInterface = self.componentInterfaceVector.get(index)
            hardwareBuffer.append(unicode(componentInterface))
            hardwareBuffer.append(CommonSeps.getInstance().NEW_LINE)
        return unicode(hardwareBuffer)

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
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.system.hardware.components.ComponentFactory import ComponentFactory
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
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.util.ABHashtable import ABHashtable


