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
# package org.allbinary.logic.system.hardware.components

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ComponentFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.VGA = Component("VGA")
        self.IDE = Component("IDE")
        self.SCSI = Component("SCSI")
        self.BRIDGE = Component("bridge")
        self.ETHERNET = Component("Ethernet")
        self.USB = Component("USB")
        self.MULTIMEDIA = Component("Multimedia")
        self.PCI = Component("PCI")
        self.RAID = Component("RAID")
        self.SMBUS = Component("SMBus")
        self.PIC = Component("PIC")
        self.Class = Component("Class")
        self.UNKNOWN = Component(CommonStrings.getInstance().UNKNOWN)

    def __init__(self):
        ComponentFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ComponentFactory.instance
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.logic.system.hardware.components.Component import Component


def _ComponentFactory_instance():
    return ComponentFactory()

lazy_static(ComponentFactory, "instance", _ComponentFactory_instance)

