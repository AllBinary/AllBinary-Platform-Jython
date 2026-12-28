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
# package org.allbinary.game.paint

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints
from ab.java.lang.JavaRuntimeStatic import java_mixed_overload

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ColorFillPaintableFactory(object):
    instance = None
    

    @staticmethod
    def getInstance_j0():
        return ColorFillPaintableFactory.instance
    

    @java_hints(basicColor="BasicColor", forThreedCanvas="bool")
    def getInstance_j2(self, basicColor, forThreedCanvas):
        from ab.org.allbinary.game.paint.ColorFillPaintable import ColorFillPaintable
        from ab.org.allbinary.game.paint.OverScanColorFillPaintable import OverScanColorFillPaintable
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
        from ab.org.allbinary.logic.system.os.OperatingSystemFactory import OperatingSystemFactory
        operatingSystem = OperatingSystemFactory.getInstance().getOperatingSystemInstance()
        if java_predicate(operatingSystem, "isOverScan"):
            return OverScanColorFillPaintable(basicColor)
        else:
            return ColorFillPaintable(basicColor)

    @java_mixed_overload
    def getInstance(self=None, *args):
        if self is None and not args: return ColorFillPaintableFactory.getInstance_j0()
        implementation = ColorFillPaintableFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, ColorFillPaintableFactory)(*args)
        return super(ColorFillPaintableFactory, self).getInstance(*args)
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
# from org.allbinary.logic.system.os.OperatingSystemFactory import OperatingSystemFactory


def _ColorFillPaintableFactory_instance():
    return ColorFillPaintableFactory()

lazy_static(ColorFillPaintableFactory, "instance", _ColorFillPaintableFactory_instance)

