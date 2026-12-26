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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class HardwareFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.tsUtil = TsUtil.getInstance()
    

    @staticmethod
    def getInstance_j0():
        return HardwareFactory.instance
    

    def __init__(self):
        HardwareFactory._init_fields(self)
    

    # throws Exception
    @java_hints(os="GenericOperatingSystem")
    def getInstance_j1(self, os):
        from ab.org.allbinary.logic.system.hardware.NoHardware import NoHardware
        from ab.org.allbinary.logic.system.hardware.android.AndroidHardware import AndroidHardware
        from ab.org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
        from ab.org.allbinary.logic.system.os.OperatingSystems import OperatingSystems
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            operatingSystems = OperatingSystems.getInstance()
            if ((os.getName() > operatingSystems.ANDROID) - (os.getName() < operatingSystems.ANDROID)) == 0:
                return AndroidHardware()
            elif ((os.getName() > operatingSystems.HARMONY) - (os.getName() < operatingSystems.HARMONY)) == 0:
                return AndroidHardware()
            raise Exception("No Hardware Imp for: " + (_js if [_js for _js in (os.getName(),)][0] is not None else "null"))
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put("Ignoring Exception Returning NoHardware", self, commonStrings.GET_INSTANCE, e)
            return NoHardware()

    def getInstance(self=None, *args):
        if self is None and not args: return HardwareFactory.getInstance_j0()
        implementation = HardwareFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, HardwareFactory)(*args)
        return super(HardwareFactory, self).getInstance(*args)
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.system.hardware.android.AndroidHardware import AndroidHardware
# from org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
# from org.allbinary.logic.system.os.OperatingSystems import OperatingSystems
# from org.allbinary.string.CommonStrings import CommonStrings


def _HardwareFactory_instance():
    return HardwareFactory()

lazy_static(HardwareFactory, "instance", _HardwareFactory_instance)

