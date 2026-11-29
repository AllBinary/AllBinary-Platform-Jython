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
# package org.allbinary.logic.system.hardware

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class SystemHardwareFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.hardwareInterface = NoHardware.getInstance()
    

    @staticmethod
    def getInstance_j0():
        return SystemHardwareFactory.instance
    

    def __init__(self):
        SystemHardwareFactory._init_fields(self)
    

    def getInstance_j1(self, operatingSystemInterface):
        from ab.org.allbinary.logic.system.hardware.NoHardware import NoHardware
        from ab.org.allbinary.logic.system.hardware.HardwareFactory import HardwareFactory
        from ab.org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
        try:
            if self.hardwareInterface == NoHardware.getInstance():
                self.hardwareInterface = HardwareFactory.getInstance().getInstance(operatingSystemInterface)
            self.logUtil.putF("Found Hardware", self, self.commonStrings.CONSTRUCTOR)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.CONSTRUCTOR, e)
        return self.hardwareInterface

    def getInstance(self=None, *args):
        if self is None and not args: return SystemHardwareFactory.getInstance_j0()
        implementation = SystemHardwareFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, SystemHardwareFactory)(*args)
        return super(SystemHardwareFactory, self).getInstance(*args)
    

    @staticmethod
    def static_toString():
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        systemHardwareFactory = SystemHardwareFactory.getInstance_j0()
            
        osBuffer = StringMaker()
        osBuffer.append("Hardware Info: \n")
        if systemHardwareFactory.hardwareInterface is not None:
            osBuffer.append(unicode(systemHardwareFactory.hardwareInterface))
        else:
            osBuffer.append(StringUtil.getInstance().NULL_STRING)
        return unicode(osBuffer)
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.logic.system.hardware.NoHardware import NoHardware


def _SystemHardwareFactory_instance():
    return SystemHardwareFactory()

lazy_static(SystemHardwareFactory, "instance", _SystemHardwareFactory_instance)

