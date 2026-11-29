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
# package org.allbinary.game.ag.layer.weapon.mine

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.layer.AllBinaryLayerFactoryInterface import AllBinaryLayerFactoryInterface


class MineLayerFactory(AllBinaryLayerFactoryInterface):

    def _init_fields(self):
        if "viewPositionFactoryInterface" not in vars(self): self.viewPositionFactoryInterface = None
    

    def __init__(self, viewPositionFactoryInterface):
        from ab.org.allbinary.view.ViewPositionFactoryInterface import ViewPositionFactoryInterface
        MineLayerFactory._init_fields(self)
        self.viewPositionFactoryInterface = viewPositionFactoryInterface
    

    # throws Exception
    def getInstance(self):
        from ab.org.allbinary.game.ag.layer.weapon.mine.MineLayer import MineLayer
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        return MineLayer(self.viewPositionFactoryInterface.getInstance())
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.view.ViewPositionFactoryInterface import ViewPositionFactoryInterface


