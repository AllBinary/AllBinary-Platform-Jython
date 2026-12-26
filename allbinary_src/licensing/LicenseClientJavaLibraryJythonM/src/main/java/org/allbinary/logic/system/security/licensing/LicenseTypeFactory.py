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
# package org.allbinary.logic.system.security.licensing

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class LicenseTypeFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.UNKNOWN = LicenseType(CommonStrings.getInstance().UNKNOWN)
        self.DEMO = LicenseType("Demo")
        self.NORMAL = LicenseType("Normal")

    def __init__(self):
        LicenseTypeFactory._init_fields(self)
    

    @staticmethod
    def getInstance_j0():
        return LicenseTypeFactory.instance
    

    @java_hints(name="str")
    def getInstance_j1(self, name):
        if java_compare_to(self.DEMO.getName(), name) == 0:
            return self.DEMO
        elif java_compare_to(self.NORMAL.getName(), name) == 0:
            return self.NORMAL
        return self.UNKNOWN

    def getInstance(self=None, *args):
        if self is None and not args: return LicenseTypeFactory.getInstance_j0()
        implementation = LicenseTypeFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, LicenseTypeFactory)(*args)
        return super(LicenseTypeFactory, self).getInstance(*args)
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.logic.system.security.licensing.LicenseType import LicenseType


def _LicenseTypeFactory_instance():
    return LicenseTypeFactory()

lazy_static(LicenseTypeFactory, "instance", _LicenseTypeFactory_instance)

