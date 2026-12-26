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
from ab.org.allbinary.logic.system.hardware.HardwareInterface import HardwareInterface


class NoHardware(HardwareInterface):
    instance = None
    

    @staticmethod
    def getInstance():
        return NoHardware.instance
    

    @java_hints(index="int")
    def getComponent(self, index):
        from ab.org.allbinary.logic.system.hardware.components.interfaces.HardwareComponentInterface import HardwareComponentInterface
        from ab.org.allbinary.logic.system.hardware.components.interfaces.NoHardwareComponent import NoHardwareComponent
        return NoHardwareComponent.getInstance()
    

    def toString(self):
        return "No Hardware"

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
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.system.hardware.components.interfaces.HardwareComponentInterface import HardwareComponentInterface
# from org.allbinary.logic.system.hardware.components.interfaces.NoHardwareComponent import NoHardwareComponent
# from org.allbinary.util.ABHashtable import ABHashtable


def _NoHardware_instance():
    return NoHardware()

lazy_static(NoHardware, "instance", _NoHardware_instance)

