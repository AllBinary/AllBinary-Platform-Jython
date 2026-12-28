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
from ab.java.lang.JavaRuntimeStatic import java_mixed_overload

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class HardwareFactory(object):
    instance = None

    def _init_fields(self):
        self.SINGLETON = NoHardware.getInstance()
    

    @staticmethod
    def getInstance_j0():
        return HardwareFactory.instance
    

    def __init__(self):
        HardwareFactory._init_fields(self)
    

    # throws Exception
    @java_hints(os="OperatingSystemInterface")
    def getInstance_j1(self, os):
        from ab.org.allbinary.logic.system.os.OperatingSystemInterface import OperatingSystemInterface
        try:
            return self.SINGLETON
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            raise e

    @java_mixed_overload
    def getInstance(self=None, *args):
        if self is None and not args: return HardwareFactory.getInstance_j0()
        implementation = HardwareFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, HardwareFactory)(*args)
        return super(HardwareFactory, self).getInstance(*args)
# from org.allbinary.logic.system.os.OperatingSystemInterface import OperatingSystemInterface
from ab.org.allbinary.logic.system.hardware.NoHardware import NoHardware


def _HardwareFactory_instance():
    return HardwareFactory()

lazy_static(HardwareFactory, "instance", _HardwareFactory_instance)

