# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.graphics.form

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class ItemIndexPaintable(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return ItemIndexPaintable.instance
    

    # throws Exception
    def paint(self, graphics, index, item, dx, dy):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
        return 0
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem


def _ItemIndexPaintable_instance():
    return ItemIndexPaintable()

lazy_static(ItemIndexPaintable, "instance", _ItemIndexPaintable_instance)

