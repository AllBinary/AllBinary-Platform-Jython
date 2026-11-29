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
# package org.allbinary.business.advertisement.search.website

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.business.advertisement.search.website.AdvertisementWebsiteInterface import AdvertisementWebsiteInterface


class BasicAdvertisementWebsite(AdvertisementWebsiteInterface):

    def _init_fields(self):
        if "websiteId" not in vars(self): self.websiteId = None
    

    def __init__(self, websiteId):
        BasicAdvertisementWebsite._init_fields(self)
        self.websiteId = websiteId
    

    def toString(self):
        return self.websiteId

    def __str__(self):
        return self.toString()


