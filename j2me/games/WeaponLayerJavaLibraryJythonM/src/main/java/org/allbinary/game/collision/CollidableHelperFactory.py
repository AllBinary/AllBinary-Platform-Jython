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
# package org.allbinary.game.collision

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class CollidableHelperFactory(object):
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.game.collision.SourceCollisionHelper import SourceCollisionHelper
        from ab.org.allbinary.game.collision.CollisionHelper import CollisionHelper
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        if Features.getInstance().isFeature(GameFeatureFactory.getInstance().COLLISIONS_WITH_SOURCE):
            return CollisionHelper(AllBinaryLayer.NULL_ALLBINARY_LAYER)
        else:
            return SourceCollisionHelper(AllBinaryLayer.NULL_ALLBINARY_LAYER)
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer


