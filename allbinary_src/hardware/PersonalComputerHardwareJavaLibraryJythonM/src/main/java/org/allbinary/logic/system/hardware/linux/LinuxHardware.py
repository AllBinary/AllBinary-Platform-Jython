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

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.org.allbinary.logic.system.hardware.HardwareInterface import HardwareInterface


class LinuxHardware(HardwareInterface):
    PCIFILE = "/proc/pci"

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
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
        self.NAME = "Linux Hardware Profile"
        self.MINHARDWARE = 5

    def __init__(self, *args):
        if len(args) == 1:
            LinuxHardware._constructor1(self, *args)
        elif len(args) == 0:
            LinuxHardware._constructor0(self, *args)
    

    @java_hints(path="str")
    def _constructor1(self, path):
        LinuxHardware._init_fields(self)
        self.init(path)
    

    def _constructor0(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        from ab.org.allbinary.logic.system.hardware.components.linux.Cpu import Cpu
        LinuxHardware._init_fields(self)
        self.init(LinuxHardware.PCIFILE)
        if self.componentInterfaceVector.size() < self.MINHARDWARE:
            raise Exception("Not Enough Data For A Valid License On Linux")
        cpu = Cpu()
        if cpu is not None:
            self.cpuInterfaceVector.add(cpu)
            self.componentInterfaceVector.add(cpu)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().OS):
            self.logUtil.putF("Hardware Data: " + (_js if [_js for _js in (unicode(self),)][0] is not None else "null"), self, self.commonStrings.CONSTRUCTOR)
    

    # throws Exception
    @java_hints(filePath="str")
    def init_j1(self, filePath):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        lineNumberReader = None
        try:
            self.init(lineNumberReader, filePath)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().OS):
                self.logUtil.put("Hardware Data: " + (_js if [_js for _js in (unicode(self),)][0] is not None else "null"), self, self.commonStrings.CONSTRUCTOR, e)
            raise e
    

    # throws Exception
    @java_hints(lineNumberReader="LineNumberReader", filePath="str")
    def init_j2(self, lineNumberReader, filePath):
        from ab.org.allbinary.logic.system.hardware.linux.PCComponentFactory import PCComponentFactory
        from ab.org.allbinary.logic.system.hardware.linux.PCComponentFactory import PCComponentFactory
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.FilePathData import FilePathData
        from ab.org.allbinary.logic.io.file.directory.SubDirectory import SubDirectory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.hardware.components.interfaces.HardwareComponentInterface import HardwareComponentInterface
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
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
            pciFile = FileReader(filePath)
            lineNumberReader = LineNumberReader(pciFile)
            if lineNumberReader is None:
                fileVector = SubDirectory.getInstance().search(filePath, AbFile.createAbFile(FilePathData.getInstance().PATH_START))
                if not (java_predicate(fileVector, "isEmpty")):
                    file = fileVector.get(0)
                    lineNumberReader = LineNumberReader(FileReader(file.getPath()))
                if lineNumberReader is None:
                    raise Exception("No Linux File Data")
            if lineNumberReader is not None:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().OS):
                    self.logUtil.putF("PCI File Found", self, self.commonStrings.CONSTRUCTOR)
                nextLine = lineNumberReader.readLine()
                while nextLine is not None:
                    if self.isNextHardware(nextLine):
                        break
                    nextLine = lineNumberReader.readLine()
                while self.isNextHardware(nextLine):
                    componentData = StringMaker()
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().OS):
                        self.logUtil.putF("Found Hardware Device: " + unicode(self.componentInterfaceVector.size()), self, self.commonStrings.CONSTRUCTOR)
                    componentData.append(nextLine)
                    componentData.append(CommonSeps.getInstance().NEW_LINE)
                    nextLine = lineNumberReader.readLine()
                    componentType = PCComponentFactory.getInstance().getComponentType(nextLine)
                    while True:
                        componentData.append(nextLine)
                        componentData.append(CommonSeps.getInstance().NEW_LINE)
                        nextLine = lineNumberReader.readLine()
                        if nextLine is None or self.isNextHardware(nextLine):
                            break
                    componentInterface = PCComponentFactory.getInstance().getInstance(componentType, unicode(componentData))
                    if componentInterface is not None:
                        self.componentInterfaceVector.add(componentInterface)
            else:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().OS):
                    self.logUtil.putF("Could not load PCI File", self, self.commonStrings.CONSTRUCTOR)
            lineNumberReader.close()
        finally:
            if lineNumberReader is not None:
                lineNumberReader.close()

    def init(self, *args):
        implementation = LinuxHardware.__dict__.get("init_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, LinuxHardware)(*args)
        return super(LinuxHardware, self).init(*args)
    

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
            hardwareBuffer.append("Component ")
            hardwareBuffer.appendint(index)
            hardwareBuffer.append(": \n")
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
    

    @java_hints(nextLine="str")
    def isNextHardware(self, nextLine):
        if nextLine is not None:
            index = nextLine.find("Bus")
            if index >= 0 and index < 4:
                return True
        return False
# from java.io.FileReader import FileReader
# from java.io.LineNumberReader import LineNumberReader
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.FilePathData import FilePathData
# from org.allbinary.logic.io.file.directory.SubDirectory import SubDirectory
# from org.allbinary.logic.string.StringMaker import StringMaker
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
# from org.allbinary.logic.system.hardware.components.linux.Cpu import Cpu
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList


