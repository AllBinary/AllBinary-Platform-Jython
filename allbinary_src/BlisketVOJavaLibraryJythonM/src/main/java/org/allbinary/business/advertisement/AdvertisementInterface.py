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
# package org.allbinary.business.advertisement

from __future__ import absolute_import, division, print_function, unicode_literals



# Java interface
class AdvertisementInterface(object):
    

    def getArtist(self):
        raise NotImplementedError()
    

    def getArtistLink(self):
        raise NotImplementedError()
    

    def getTitle(self):
        raise NotImplementedError()
    

    def getDateAdded(self):
        raise NotImplementedError()
    

    def getDirectory(self):
        raise NotImplementedError()
    

    def getFramedLink(self):
        raise NotImplementedError()
    

    def getListPrice(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        raise NotImplementedError()
    

    def getOurPrice(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        raise NotImplementedError()
    

    def getRank(self):
        raise NotImplementedError()
    

    def getImage(self):
        from ab.org.allbinary.business.advertisement.image.AdvertisementImageInterface import AdvertisementImageInterface
        raise NotImplementedError()
    

    def getProduct(self):
        from ab.org.allbinary.business.advertisement.product.AdvertisementProductInterface import AdvertisementProductInterface
        raise NotImplementedError()
    

    def getThumbnail(self):
        from ab.org.allbinary.business.advertisement.thumbnail.AdvertisementThumbnailInterface import AdvertisementThumbnailInterface
        raise NotImplementedError()
    

    def getDisplayInBrowserContraintsInterface(self):
        from ab.org.allbinary.logic.control.contraints.display.browser.DisplayInBrowserContraintsInterface import DisplayInBrowserContraintsInterface
        raise NotImplementedError()
    

    def setArtist(self, artist):
        raise NotImplementedError()
    

    def setArtistLink(self, artistLink):
        raise NotImplementedError()
    

    def setTitle(self, title):
        raise NotImplementedError()
    

    def setDateAdded(self, dateAdded):
        raise NotImplementedError()
    

    def setDirectory(self, directory):
        raise NotImplementedError()
    

    def setFramedLink(self, framedLink):
        raise NotImplementedError()
    

    def setRank(self, rank):
        raise NotImplementedError()
    

    def setImage(self, AdvertisementImageInterface):
        from ab.org.allbinary.business.advertisement.image.AdvertisementImageInterface import AdvertisementImageInterface
        raise NotImplementedError()
    

    def setProduct(self, AdvertisementProductInterface):
        from ab.org.allbinary.business.advertisement.product.AdvertisementProductInterface import AdvertisementProductInterface
        raise NotImplementedError()
    

    def setThumbnail(self, AdvertisementThumbnailInterface):
        from ab.org.allbinary.business.advertisement.thumbnail.AdvertisementThumbnailInterface import AdvertisementThumbnailInterface
        raise NotImplementedError()
# from org.allbinary.business.advertisement.image.AdvertisementImageInterface import AdvertisementImageInterface
# from org.allbinary.business.advertisement.product.AdvertisementProductInterface import AdvertisementProductInterface
# from org.allbinary.business.advertisement.thumbnail.AdvertisementThumbnailInterface import AdvertisementThumbnailInterface
# from org.allbinary.business.user.commerce.money.Money import Money
# from org.allbinary.logic.control.contraints.display.browser.DisplayInBrowserContraintsInterface import DisplayInBrowserContraintsInterface


