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
# package org.allbinary.graphics.displayable.screen

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ScreenRepaintProcessorFactory(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return ScreenRepaintProcessorFactory.instance
    

    def __init__(self):
        pass
    

    @java_hints(displayable="Displayable")
    def create(self, displayable):
        from ab.org.allbinary.graphics.displayable.screen.ScreenRepaintProcessor import ScreenRepaintProcessor
        from ab.javax.microedition.lcdui.Displayable import Displayable
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        from ab.org.allbinary.canvas.Processor import Processor
        if not (java_predicate(J2MEUtil, "isJ2ME")):
            return ScreenRepaintProcessor(displayable)
        else:
            return Processor.getInstance()
# from javax.microedition.lcdui.Displayable import Displayable
# from org.allbinary.J2MEUtil import J2MEUtil
# from org.allbinary.canvas.Processor import Processor


def _ScreenRepaintProcessorFactory_instance():
    return ScreenRepaintProcessorFactory()

lazy_static(ScreenRepaintProcessorFactory, "instance", _ScreenRepaintProcessorFactory_instance)

