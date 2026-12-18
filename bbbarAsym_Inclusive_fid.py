from HiggsAnalysis.CombinedLimit.PhysicsModel import *
import ROOT, os


class bbbarAsym(PhysicsModel):
    "assume the SM coupling but let the Higgs mass to float"
    def __init__(self):
        PhysicsModel.__init__(self)



    def doParametersOfInterest(self):
        ##measurement of fiducial volume xsec asym
        ##---nominal particle level xsec ratio bbar/b
        dict_ratio_xsec_nom={
            'allch':{
                "2016preVFP":1.00286,
                "2016postVFP":1.00186,
                "2017":1.00094,
                "2018":1.00033,
            },

            'ee':{
                "2016preVFP":1.00338,
                "2016postVFP":1.00161,
                "2017":1.00282,
                "2018":0.99970,
            },

            'mm':{
                "2016preVFP":1.00230,
                "2016postVFP":1.00216,
                "2017":0.99796,
                "2018":1.00126,
            }
            
        }


        ##---
        ##r_bbar = C*(1+1/R)/2 * (1+A_b)
        ##r_b   = C*(1+R)/2 * (1-A_b)
        
        ## R-factor should be applied in 'getYieldScale' function...need bin name
        ## So, r_bbar/Rfractor_bbar = C(1+A_b)
        ## So, r_b/Rfractor_b = C(1-A_b)
        
        ###---
        print("<doParametersOfInterest>")
        """Create POI out of signal strength """
        #####---POIs -> slope/intercept  -> slopeshape's signal strength & nominal shape's signal strength.

        POI_LIST=[]
        self.modelBuilder.doVar("A_b[0,-1,1]")

        self.modelBuilder.doVar("C[1,0.1,2]")


        POI_LIST.append('A_b')
        ##---define R--##
        for ch in dict_ratio_xsec_nom:
            for era in dict_ratio_xsec_nom[ch]:
                Rname='R'+ch+era
                this_R=str(dict_ratio_xsec_nom[ch][era])
                self.modelBuilder.factory_( f'expr::{Rname}(\"{this_R}\", C)')
                ## So, r_bbar/Rfractor_bbar = C(1+A_b)
                ## So, r_b/Rfractor_b = C(1-A_b)
                Rfactorbbar_Name='Rfac_bbar'+ch+era
                Rfactorb_Name   ='Rfac_b'   +ch+era

                ##r_bbar = C*(1+1/R)/2 * (1+A_b)
                ##--->Rfactor = [1+1/R]/2
                this_Rfactorbbar ='(1+1/@0)/2'  ##@0 = R


                ##r_b   = C*(1+R)/2 * (1-A_b)
                ##--->Rfactor = [1+R]/2
                this_Rfactorb ='(1+@0)/2'  ##@0 = R


                self.modelBuilder.factory_( f'expr::{Rfactorbbar_Name}(\"{this_Rfactorbbar}\", {Rname})')
                self.modelBuilder.factory_( f'expr::{Rfactorb_Name}(\"{this_Rfactorb}\", {Rname})')
                
                ##---
                r_bbar_name = "r_bbar"+ch+era
                r_b_name    = "r_b"   +ch+era

                this_r_bbar = "@0*@1*(1.+@2)" ## @0 = C / @1 = Rfactorbbar_Name / @2=A_b
                this_r_b     = "@0*@1*(1.-@2)" ## @0 = C / @1 = Rfactorb_Name    / @2=A_b
                self.modelBuilder.factory_( f'expr::{r_bbar_name}(\"{this_r_bbar}\", C,{Rfactorbbar_Name},A_b)')
                self.modelBuilder.factory_( f'expr::{r_b_name}(\"{this_r_b}\", C,{Rfactorb_Name},A_b)')






        

        POIS=",".join(POI_LIST)
        print(POIS)
        self.modelBuilder.doSet("POI",POIS)


    def setPhysicsOptions(self,physOptions):
        print("<setPhysicsOptions>")
        print(str(physOptions))

        self.opt1=False
        for po in physOptions:
            if po=="someoption":
                self.opt1=True
        
    def getYieldScale(self,bin,process): ##bin process in datacard
        this_ch='allch'
        this_era=''
        if 'ee' in bin: this_ch='ee'
        if 'mm' in bin: this_ch='mm'
        if '2016preVFP' in bin : this_era='2016preVFP'
        if '2016postVFP' in bin : this_era='2016postVFP'
        if '2017' in bin : this_era='2017'
        if '2018' in bin : this_era='2018'

        
        scale=1
        if 'DYbminus' in process:
            
            #r_b_name    = "r_b"   +ch+era

            r_b_name= "r_b" + this_ch+this_era
            print("DY b-")
            scale=r_b_name
            
        elif 'DYbplus' in process:
            #r_bbar_name = "r_bbar"+ch+era

            print("DY b+")
            r_bbar_name= "r_bbar" + this_ch+this_era
            scale=r_bbar_name

        print(process,scale)
        return scale
bbbarAsymFit=bbbarAsym()
