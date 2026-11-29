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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
# from javax.swing.ImageIcon import ImageIcon


@java_inherited_overloads
class ImageIconUnique(ImageIcon):
    def _java_defaults(self):
        vars(self).setdefault("id", 0)

    def _init_fields(self):
        if "id" not in vars(self): self.id = 0
    

    def __init__(self, bufferedImage, index):
        ImageIconUnique._java_defaults(self)
        super(ImageIconUnique, self).__init__(bufferedImage)
        ImageIconUnique._init_fields(self)
        self.setId(index)
    

    def getId(self):
        return self.id
    

    def setId(self, id):
        self.id = id
# from java.awt.image.BufferedImage import BufferedImage


