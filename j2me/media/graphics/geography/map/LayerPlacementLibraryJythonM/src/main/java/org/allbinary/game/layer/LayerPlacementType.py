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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals



class LayerPlacementType(object):

    def _init_fields(self):
        if "type_" not in vars(self): self.type_ = 0
    

    def __init__(self, type_):
        LayerPlacementType._init_fields(self)
        self.type_ = type_
    

    def getType(self):
        return self.type_
    

    def setType(self, type_):
        self.type_ = type_


