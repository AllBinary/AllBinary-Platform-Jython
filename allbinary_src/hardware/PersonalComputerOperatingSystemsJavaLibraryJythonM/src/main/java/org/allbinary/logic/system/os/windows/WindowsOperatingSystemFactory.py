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
# package org.allbinary.logic.system.os.windows

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class WindowsOperatingSystemFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return WindowsOperatingSystemFactory.instance
    

    def __init__(self):
        WindowsOperatingSystemFactory._init_fields(self)
    

    def getOperatingSystemInstance(self):
        from ab.org.allbinary.logic.system.os.windows.WindowsOS import WindowsOS
        from ab.org.allbinary.logic.system.os.windows.WindowsOS import WindowsOS
        from ab.org.allbinary.logic.system.os.windows.WindowsOS import WindowsOS
        from ab.org.allbinary.logic.system.os.windows.WindowsOS import WindowsOS
        from ab.org.allbinary.logic.system.os.windows.WindowsOS import WindowsOS
        from ab.org.allbinary.logic.system.os.windows.WindowsOS import WindowsOS
        from ab.org.allbinary.logic.system.os.windows.WindowsOS import WindowsOS
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        from ab.org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
        from ab.org.allbinary.logic.system.os.NoOperatingSystem import NoOperatingSystem
        from ab.org.allbinary.logic.system.os.OperatingSystems import OperatingSystems
        from ab.org.allbinary.logic.system.os.SystemProperties import SystemProperties
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            operatingSystems = OperatingSystems.getInstance()
            osName = SystemProperties.getInstance().getName()
            operatingSystemInterface = None
            if java_compare_to(osName, operatingSystems.WINDOWS_NT) == 0:
                operatingSystemInterface = WindowsOS()
            elif java_compare_to(osName, operatingSystems.WINDOWS_10) == 0:
                operatingSystemInterface = WindowsOS()
            elif java_compare_to(osName, operatingSystems.WINDOWS_11) == 0:
                operatingSystemInterface = WindowsOS()
            elif java_compare_to(osName, operatingSystems.WINDOWS2000) == 0:
                operatingSystemInterface = WindowsOS()
            elif java_compare_to(osName, operatingSystems.WINDOWS_XP) == 0:
                operatingSystemInterface = WindowsOS()
            elif java_compare_to(osName, operatingSystems.WINDOWS_VISTA) == 0:
                operatingSystemInterface = WindowsOS()
            else:
                if java_predicate(operatingSystems, "isUnknownSpecificOSAllowed"):
                    operatingSystemInterface = WindowsOS()
                else:
                    raise Exception("Specific Windows OS Not Supported: " + (osName if osName is not None else "null"))
            return operatingSystemInterface
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().FACTORYERROR):
                commonStrings = CommonStrings.getInstance()
                self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.GET_INSTANCE, e)
            return NoOperatingSystem.NO_OPERATING_SYSTEM
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
# from org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
# from org.allbinary.logic.system.os.NoOperatingSystem import NoOperatingSystem
# from org.allbinary.logic.system.os.OperatingSystems import OperatingSystems
# from org.allbinary.logic.system.os.SystemProperties import SystemProperties
# from org.allbinary.string.CommonStrings import CommonStrings


def _WindowsOperatingSystemFactory_instance():
    return WindowsOperatingSystemFactory()

lazy_static(WindowsOperatingSystemFactory, "instance", _WindowsOperatingSystemFactory_instance)

