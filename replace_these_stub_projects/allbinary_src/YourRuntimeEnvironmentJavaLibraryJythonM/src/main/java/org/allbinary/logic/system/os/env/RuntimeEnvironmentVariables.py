# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.logic.system.os.env

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.System import System
from ab.java.lang.Runtime import Runtime
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
import os
import platform


class RuntimeEnvironmentVariables(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
    

    def __init__(self):
        RuntimeEnvironmentVariables._init_fields(self)
    

    def getTest1(self):
        return System.getProperty("java.java.home")
    

    @java_hints(var="str")
    def getVariable(self, var):
        from ab.java.util.Properties import Properties
        environmentVariables = self.get()
        return environmentVariables.getProperty(var)
    

    def get(self):
        from ab.java.io.BufferedReader import BufferedReader
        from ab.java.io.InputStreamReader import InputStreamReader
        from ab.java.util.Properties import Properties
        from ab.org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
        from ab.org.allbinary.logic.system.os.OperatingSystemFactory import OperatingSystemFactory
        from ab.org.allbinary.logic.system.os.OperatingSystems import OperatingSystems
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            process = None
            environmentVariables = Properties()
            operatingSystemInterface = OperatingSystemFactory.getInstance().getOperatingSystemInstance()
            osName = operatingSystemInterface.getName()
            linuxCommand = "env"
            windowsCommand = "cmd.exe /c set"
            solarisCommand = linuxCommand
            operatingSystems = OperatingSystems.getInstance()
            if java_compare_to(osName, operatingSystems.LINUX) == 0:
                process = Runtime.getRuntime().exec_(linuxCommand)
            elif osName.find(operatingSystems.WINDOWS) >= 0:
                process = Runtime.getRuntime().exec_(windowsCommand)
            elif java_compare_to(osName, operatingSystems.SOLARIS) == 0:
                process = Runtime.getRuntime().exec_(solarisCommand)
            else:
                raise Exception()
            processInputStreamReader = InputStreamReader(process.getInputStream())
            bufferedReader = BufferedReader(processInputStreamReader)
            keyValuePair = None
            while ([keyValuePair for keyValuePair in (bufferedReader.readLine(),)][0]) is not None:
                index = keyValuePair.find('=')
                key = java_substring(keyValuePair, 0, index)
                value = java_substring(keyValuePair, (_jw if [_jw for _jw in (index + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
                environmentVariables.put(key, value)
            return environmentVariables
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().OSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "get()", e)
            return None
    

    def getTempDir(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            return System.getProperty("java.io.tmpdir")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().OSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "getTempDir()", e)
            return None
    

    def getLibraryPath(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            return System.getProperty("java.library.path")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().OSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "getLibraryPath()", e)
            return None
    

    def getClassPath(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            return System.getProperty("java.class.path")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().OSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "getClassPath()", e)
            return None
    

    @java_hints(libPath="str")
    def updateLibraryPath(self, libPath):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            existingPath = self.getLibraryPath()
            System.setProperty("java.library.path", (libPath if libPath is not None else "null") + ":" + (existingPath if existingPath is not None else "null"))
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().OSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "updateLibraryPath()", e)
    

    def getUserHome(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            return System.getProperty("user.home")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().OSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "getUserHome()", e)
            return None
    

    def getUserDir(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            return System.getProperty("user.dir")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().OSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "getUserDir()", e)
            return None
    

    def set(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            pass
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().OSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "get()", e)
    

    @java_hints(var="str", val="str")
    def setVariable(self, var, val):
        from ab.org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
        from ab.org.allbinary.logic.system.os.OperatingSystemFactory import OperatingSystemFactory
        from ab.org.allbinary.logic.system.os.OperatingSystems import OperatingSystems
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            process = None
            operatingSystemInterface = OperatingSystemFactory.getInstance().getOperatingSystemInstance()
            operatingSystems = OperatingSystems.getInstance()
            osName = operatingSystemInterface.getName()
            windowsCommand = "cmd.exe /c set" + (var if var is not None else "null") + "=" + (val if val is not None else "null")
            if java_compare_to(osName, operatingSystems.LINUX) == 0:
                raise Exception()
            elif osName.find(operatingSystems.WINDOWS) >= 0:
                process = Runtime.getRuntime().exec_(windowsCommand)
            elif java_compare_to(osName, operatingSystems.SOLARIS) == 0:
                raise Exception()
            else:
                raise Exception()
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().OSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "setVariable()", e)
# from java.io.BufferedReader import BufferedReader
# from java.io.InputStreamReader import InputStreamReader
# from java.util.Properties import Properties
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
# from org.allbinary.logic.system.os.OperatingSystemFactory import OperatingSystemFactory
# from org.allbinary.logic.system.os.OperatingSystems import OperatingSystems
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


