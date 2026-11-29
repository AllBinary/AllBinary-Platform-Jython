# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.game.input.analog

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class AnalogLocationInputFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.list_ = BasicArrayListD()
    

    @staticmethod
    def getInstance():
        return AnalogLocationInputFactory.instance
    

    def __init__(self):
        AnalogLocationInputFactory._init_fields(self)
    

    def addPlayer(self, playerInputId):
        from ab.org.allbinary.game.input.analog.AnalogLocationInput import AnalogLocationInput
        from ab.org.allbinary.game.input.analog.AnalogLocationInput import AnalogLocationInput
        from ab.org.allbinary.game.input.analog.AnalogLocationInput import AnalogLocationInput
        analogLocationInput = AnalogLocationInput.NULL_ANALOG_LOCATION_INPUT
        if playerInputId < self.list_.size():
            analogLocationInput = self.list_.get(playerInputId)
        if analogLocationInput == AnalogLocationInput.NULL_ANALOG_LOCATION_INPUT:
            analogLocationInput = AnalogLocationInput(playerInputId)
            self.list_.add(analogLocationInput)
    

    def getInstanceForPlayer(self, playerInputId):
        return self.list_.get(playerInputId)
    

    def getList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.list_
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _AnalogLocationInputFactory_instance():
    return AnalogLocationInputFactory()

lazy_static(AnalogLocationInputFactory, "instance", _AnalogLocationInputFactory_instance)

