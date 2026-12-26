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
# package org.allbinary.logic.system.hardware.components.linux

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.system.hardware.components.interfaces.CpuInterface import CpuInterface
from ab.org.allbinary.logic.system.hardware.components.interfaces.HardwareComponentInterface import HardwareComponentInterface


class Cpu(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(CpuInterface, HardwareComponentInterface))

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.CPUFILE = "/proc/cpuinfo"
        if "cpuHashMap" not in vars(self): self.cpuHashMap = None

    def __init__(self, *args):
        if len(args) == 1:
            Cpu._constructor1(self, *args)
        elif len(args) == 0:
            Cpu._constructor0(self, *args)
    

    @java_hints(filePath="str")
    def _constructor1(self, filePath):
        Cpu._init_fields(self)
        self.init(filePath)
    

    def _constructor0(self):
        Cpu._init_fields(self)
        self.init(self.CPUFILE)
    

    # throws Exception
    @java_hints(filePath="str")
    def init_j1(self, filePath):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        lineNumberReader = None
        try:
            self.init(lineNumberReader, filePath)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().OS):
                self.logUtil.put(unicode(StringMaker().append("Cpu Data: ").append(unicode(self))), self, self.commonStrings.CONSTRUCTOR, e)
            raise e
    

    # throws Exception
    @java_hints(lineNumberReader="LineNumberReader", filePath="str")
    def init_j2(self, lineNumberReader, filePath):
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.FilePathData import FilePathData
        from ab.org.allbinary.logic.io.file.directory.SubDirectory import SubDirectory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        try:
            fileReader = FileReader(filePath)
            lineNumberReader = LineNumberReader(fileReader)
            self.cpuHashMap = StdUtil.getInstance().createHashMap()
            if lineNumberReader is None:
                fileVector = SubDirectory.getInstance().search(filePath, AbFile.createAbFile(FilePathData.getInstance().PATH_START))
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().OS):
                    self.logUtil.putF(unicode(StringMaker().append("Cpu File BasicArrayList Size: ").appendint(fileVector.size())), self, self.commonStrings.CONSTRUCTOR)
                if not (java_predicate(fileVector, "isEmpty")):
                    file = fileVector.get(0)
                    lineNumberReader = LineNumberReader(FileReader(file.getPath()))
            if lineNumberReader is not None:
                nextLine = lineNumberReader.readLine()
                while nextLine is not None:
                    index = nextLine.find(':')
                    if index >= 0:
                        key = java_substring(nextLine, 0, index)
                        valueIndex = (_jw if [_jw for _jw in (index + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                        value = java_substring(nextLine, valueIndex, len(nextLine))
                        if key.find(unicode(CpuInfo.PROCESSOR)) >= 0:
                            self.cpuHashMap.put(CpuInfo.PROCESSOR, value)
                        if key.find(unicode(CpuInfo.VENDORID)) >= 0:
                            self.cpuHashMap.put(CpuInfo.VENDORID, value)
                        if key.find(unicode(CpuInfo.CPUFAMILY)) >= 0:
                            self.cpuHashMap.put(CpuInfo.CPUFAMILY, value)
                        if key.find(unicode(CpuInfo.MODEL)) >= 0:
                            self.cpuHashMap.put(CpuInfo.MODEL, value)
                        if key.find(unicode(CpuInfo.MODELNAME)) >= 0:
                            self.cpuHashMap.put(CpuInfo.MODELNAME, value)
                        if key.find(unicode(CpuInfo.STEPPING)) >= 0:
                            self.cpuHashMap.put(CpuInfo.STEPPING, value)
                        if key.find(unicode(CpuInfo.CPUMHZ)) >= 0:
                            self.cpuHashMap.put(CpuInfo.CPUMHZ, value)
                        if key.find(unicode(CpuInfo.CACHESIZE)) >= 0:
                            self.cpuHashMap.put(CpuInfo.CACHESIZE, value)
                    nextLine = lineNumberReader.readLine()
        finally:
            if lineNumberReader is not None:
                lineNumberReader.close()

    def init(self, *args):
        implementation = Cpu.__dict__.get("init_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, Cpu)(*args)
        return super(Cpu, self).init(*args)
    

    def getProcessor(self):
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        return self.cpuHashMap.get(CpuInfo.PROCESSOR)
    

    def getVendorId(self):
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        return self.cpuHashMap.get(CpuInfo.VENDORID)
    

    def getCpuFamily(self):
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        return self.cpuHashMap.get(CpuInfo.CPUFAMILY)
    

    def getModel(self):
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        return self.cpuHashMap.get(CpuInfo.MODEL)
    

    def getModelName(self):
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        return self.cpuHashMap.get(CpuInfo.MODELNAME)
    

    def getStepping(self):
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        return self.cpuHashMap.get(CpuInfo.STEPPING)
    

    def getCpuSpeed(self):
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        return self.cpuHashMap.get(CpuInfo.CPUMHZ)
    

    def getCacheSize(self):
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        return self.cpuHashMap.get(CpuInfo.CACHESIZE)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(cpuInterface="CpuInterface")
    def compareTo_j1_1(self, cpuInterface):
        return True
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(componentInterface="HardwareComponentInterface")
    def compareTo_j1_2(self, componentInterface):
        return True

    def compareTo(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "CpuInterface" for base in type(args[0]).__mro__)):
            return Cpu.__dict__["compareTo_j1_1"].__get__(self, Cpu)(*args)
        if len(args) == 1:
            return Cpu.__dict__["compareTo_j1_2"].__get__(self, Cpu)(*args)
        implementation = Cpu.__dict__.get("compareTo_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, Cpu)(*args)
        return super(Cpu, self).compareTo(*args)
    

    def toString(self):
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        from ab.org.allbinary.logic.system.hardware.components.linux.CpuInfo import CpuInfo
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        commonLabels = CommonLabels.getInstance()
        commonSeps = CommonSeps.getInstance()
        stringMaker = StringMaker()
        stringMaker.append(unicode(CpuInfo.PROCESSOR)).append(commonLabels.COLON_SEP).append(self.getProcessor())
        stringMaker.append(commonSeps.NEW_LINE)
        stringMaker.append(unicode(CpuInfo.VENDORID)).append(commonLabels.COLON_SEP).append(self.getVendorId())
        stringMaker.append(commonSeps.NEW_LINE)
        stringMaker.append(unicode(CpuInfo.CPUFAMILY)).append(commonLabels.COLON_SEP).append(self.getCpuFamily())
        stringMaker.append(commonSeps.NEW_LINE)
        stringMaker.append(unicode(CpuInfo.MODEL)).append(commonLabels.COLON_SEP).append(self.getModel())
        stringMaker.append(commonSeps.NEW_LINE)
        stringMaker.append(unicode(CpuInfo.MODELNAME)).append(commonLabels.COLON_SEP).append(self.getModelName())
        stringMaker.append(commonSeps.NEW_LINE)
        stringMaker.append(unicode(CpuInfo.STEPPING)).append(commonLabels.COLON_SEP).append(self.getStepping())
        stringMaker.append(commonSeps.NEW_LINE)
        stringMaker.append(unicode(CpuInfo.CPUMHZ)).append(commonLabels.COLON_SEP).append(self.getCpuSpeed())
        stringMaker.append(commonSeps.NEW_LINE)
        stringMaker.append(unicode(CpuInfo.CACHESIZE)).append(commonLabels.COLON_SEP).append(self.getCacheSize())
        return unicode(stringMaker)

    def __str__(self):
        return self.toString()
# from java.io.FileReader import FileReader
# from java.io.LineNumberReader import LineNumberReader
# from java.util.HashMap import HashMap
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.FilePathData import FilePathData
# from org.allbinary.logic.io.file.directory.SubDirectory import SubDirectory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList


