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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class VehicleProperties(object):

    def _init_fields(self):
        if "velocityProperties" not in vars(self): self.velocityProperties = None
        if "vehicleFrictionProperties" not in vars(self): self.vehicleFrictionProperties = None
    

    @java_hints(velocityProperties="VelocityProperties", vehicleFrictionProperties="VehicleFrictionProperties")
    def __init__(self, velocityProperties, vehicleFrictionProperties):
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        VehicleProperties._init_fields(self)
        self.velocityProperties = velocityProperties
        self.vehicleFrictionProperties = vehicleFrictionProperties
    

    def getVehicleFrictionProperties(self):
        return self.vehicleFrictionProperties
    

    @java_hints(vehicleFrictionProperties="VehicleFrictionProperties")
    def setVehicleFrictionProperties(self, vehicleFrictionProperties):
        self.vehicleFrictionProperties = vehicleFrictionProperties
    

    def getVelocityProperties(self):
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        return self.velocityProperties
# from org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties


