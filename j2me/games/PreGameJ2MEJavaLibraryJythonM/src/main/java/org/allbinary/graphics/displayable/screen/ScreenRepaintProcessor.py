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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.canvas.Processor import Processor


@java_inherited_overloads
class ScreenRepaintProcessor(Processor):
    def _java_defaults(self):
        vars(self).setdefault("displayable", None)

    def _init_fields(self):
        if "displayable" not in vars(self): self.displayable = None
    

    @java_hints(displayable="Displayable")
    def __init__(self, displayable):
        ScreenRepaintProcessor._java_defaults(self)
        from ab.javax.microedition.lcdui.Displayable import Displayable
        super(ScreenRepaintProcessor, self).__init__()
        ScreenRepaintProcessor._init_fields(self)
        self.displayable = displayable
    

    # throws Exception
    def process(self):
        from ab.org.allbinary.graphics.displayable.screen.ScreenRepaintUtil import ScreenRepaintUtil
        ScreenRepaintUtil.repaint(self.displayable)
# from javax.microedition.lcdui.Displayable import Displayable


