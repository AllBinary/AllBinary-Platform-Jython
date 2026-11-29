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
# package org.allbinary.canvas

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.canvas.Processor import Processor


@java_inherited_overloads
class RunnableCanvasRefreshHelper(Processor):
    def _java_defaults(self):
        vars(self).setdefault("runnableCanvas", None)

    def _init_fields(self):
        if "runnableCanvas" not in vars(self): self.runnableCanvas = None
    

    def __init__(self, runnableCanvas):
        RunnableCanvasRefreshHelper._java_defaults(self)
        from ab.org.allbinary.graphics.displayable.MyCanvas import MyCanvas
        super(RunnableCanvasRefreshHelper, self).__init__()
        RunnableCanvasRefreshHelper._init_fields(self)
        self.runnableCanvas = runnableCanvas
    

    def process(self):
        self.runnableCanvas.repaint()
# from org.allbinary.graphics.displayable.MyCanvas import MyCanvas


