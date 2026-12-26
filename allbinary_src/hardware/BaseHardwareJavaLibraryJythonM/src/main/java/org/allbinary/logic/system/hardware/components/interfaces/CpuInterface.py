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
# package org.allbinary.logic.system.hardware.components.interfaces

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class CpuInterface(object):
    

    def getProcessor(self):
        raise NotImplementedError()
    

    def getVendorId(self):
        raise NotImplementedError()
    

    def getCpuFamily(self):
        raise NotImplementedError()
    

    def getModel(self):
        raise NotImplementedError()
    

    def getModelName(self):
        raise NotImplementedError()
    

    def getStepping(self):
        raise NotImplementedError()
    

    def getCpuSpeed(self):
        raise NotImplementedError()
    

    def getCacheSize(self):
        raise NotImplementedError()
    

    @java_hints(cpuInterface="CpuInterface")
    def compareTo(self, cpuInterface):
        raise NotImplementedError()


