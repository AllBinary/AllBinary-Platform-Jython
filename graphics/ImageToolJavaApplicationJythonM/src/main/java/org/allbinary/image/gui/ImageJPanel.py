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
# package org.allbinary.image.gui

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
# from javax.swing.JPanel import JPanel


@java_inherited_overloads
class ImageJPanel(JPanel):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("canvasStrings", None)
        vars(self).setdefault("isDrawn", False)
        vars(self).setdefault("bufferedImage", None)

    def _init_fields(self):
        from ab.org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.canvasStrings = CanvasStrings.getInstance()
        self.isDrawn = False
        if "bufferedImage" not in vars(self): self.bufferedImage = None
    

    @java_hints(bufferedImage="BufferedImage")
    def __init__(self, bufferedImage):
        ImageJPanel._java_defaults(self)
        super(ImageJPanel, self).__init__()
        ImageJPanel._init_fields(self)
        self.initComponents()
        self.bufferedImage = bufferedImage
        self.setSize(self.bufferedImage.getWidth(None), self.bufferedImage.getHeight(None))
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        if not (self.isDrawn):
            self.logUtil.putF(self.commonStrings.START, self, self.canvasStrings.PAINT)
            graphics.drawImage(self.bufferedImage, 0, 0, self.bufferedImage.getWidth(None), self.bufferedImage.getHeight(None), None)
            self.isDrawn = True
    

    def initComponents(self):
        layout = GroupLayout(self)
        self.setLayout(layout)
        layout.setHorizontalGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGap(0, 400, 32767))
        layout.setVerticalGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGap(0, 300, 32767))
# from java.awt.Graphics import Graphics
# from java.awt.image.BufferedImage import BufferedImage
# from org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from javax.swing.GroupLayout import GroupLayout


