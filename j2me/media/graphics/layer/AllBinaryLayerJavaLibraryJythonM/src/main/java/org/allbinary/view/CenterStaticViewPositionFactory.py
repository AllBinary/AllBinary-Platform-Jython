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
# package org.allbinary.view

from __future__ import absolute_import, division, print_function, unicode_literals



class CenterStaticViewPositionFactory(object):
    

    def __init__(self):
        pass
    

    def getInstance(self, z):
        from ab.org.allbinary.view.StaticViewPosition import StaticViewPosition
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        displayInfoSingleton = DisplayInfoSingleton.getInstance()
        return StaticViewPosition((displayInfoSingleton.getLastWidth() >> 1), (displayInfoSingleton.getLastHeight() >> 1), z)
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton


