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
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import lazy_static


class HardwareFactory(object):
    instance = None
    

    @staticmethod
    def getInstance_j0():
        return HardwareFactory.instance
    

    def __init__(self):
        pass
    

    # throws Exception
    @staticmethod
    @java_hints(os="GenericOperatingSystem")
    def getInstance_j1(os):
        from ab.org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
        from ab.org.allbinary.logic.system.os.OperatingSystems import OperatingSystems
        from ab.org.allbinary.logic.system.hardware.linux.LinuxHardware import LinuxHardware
        from ab.org.allbinary.logic.system.hardware.windows.WindowsHardware import WindowsHardware
        try:
            operatingSystems = OperatingSystems.getInstance()
            if java_compare_to(os.getName(), operatingSystems.LINUX) == 0:
                return LinuxHardware()
            elif os.getName().find(operatingSystems.WINDOWS) >= 0:
                return WindowsHardware()
            raise Exception("No Hardware Imp for: " + (_js if [_js for _js in (os.getName(),)][0] is not None else "null"))
        except Exception as e:
            raise e

    @staticmethod
    def getInstance(*args):
        return getattr(HardwareFactory, "getInstance_j" + unicode(len(args)))(*args)
# from org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
# from org.allbinary.logic.system.os.OperatingSystems import OperatingSystems
# from org.allbinary.logic.system.hardware.linux.LinuxHardware import LinuxHardware
# from org.allbinary.logic.system.hardware.windows.WindowsHardware import WindowsHardware


def _HardwareFactory_instance():
    return HardwareFactory()

lazy_static(HardwareFactory, "instance", _HardwareFactory_instance)

