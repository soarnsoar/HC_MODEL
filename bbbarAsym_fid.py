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
            "inclusive":{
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
            },
            "high_peak":{
                'allch':{
                    "2016preVFP":1.00774,
                    "2016postVFP":1.00118,
                    "2017":0.99391,
                    "2018":1.00166,
                },

                'ee':{
                    "2016preVFP":1.00995,
                    "2016postVFP":1.00004,
                    "2017":0.99691,
                    "2018":1.00420,
                },

                'mm':{
                    "2016preVFP":1.00538,
                    "2016postVFP":1.00249,
                    "2017":0.98911,
                    "2018":0.99789,
                }

                
            },
            "mid_peak":{
                'allch':{
                    "2016preVFP":1.00286,
                    "2016postVFP":1.00219,
                    "2017":1.00256,
                    "2018":0.99930,
                },

                'ee':{
                    "2016preVFP":1.00402,
                    "2016postVFP":1.00418,
                    "2017":1.00144,
                    "2018":0.99714
                },

                'mm':{
                    "2016preVFP":1.00162,
                    "2016postVFP":0.99994,
                    "2017":1.00434,
                    "2018":1.00253,
                }


            },
            "low_peak":{
                'allch':{
                    "2016preVFP":1.00051,
                    "2016postVFP":0.99964,
                    "2017":1.00180,
                    "2018":1.00031,
                },

                'ee':{
                    "2016preVFP":0.99730,
                    "2016postVFP":0.99810,
                    "2017":1.00830,
                    "2018":1.00046,
                },

                'mm':{
                    "2016preVFP":1.00397,
                    "2016postVFP":1.00141,
                    "2017":0.99149,
                    "2018":1.00007,
                }


            },
            "broad":{
                'allch':{
                    "2016preVFP":0.99957,
                    "2016postVFP":1.00561,
                    "2017":1.00529,
                    "2018":1.00132,
                },

                'ee':{
                    "2016preVFP":1.00197,
                    "2016postVFP":1.00241,
                    "2017":1.00643,
                    "2018":0.99918,
                },

                'mm':{
                    "2016preVFP":0.99699,
                    "2016postVFP":1.00931,
                    "2017":1.00346,
                    "2018":1.00452,
                }


            },



            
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
        for rapitiy_bin in ['high_peak','mid_peak','low_peak',"broad"]:
            self.modelBuilder.doVar(f"A_b_{rapitiy_bin}[0,-1,1]")
            
            self.modelBuilder.doVar(f"C_{rapitiy_bin}[1,0.1,2]")


            POI_LIST.append(f'A_b_{rapitiy_bin}')
            ##---define R--##
            for ch in dict_ratio_xsec_nom[rapitiy_bin]:
                for era in dict_ratio_xsec_nom[rapitiy_bin][ch]:
                    Rname='R'+ch+era+rapitiy_bin
                    this_R=str(dict_ratio_xsec_nom[rapitiy_bin][ch][era])
                    self.modelBuilder.factory_( f'expr::{Rname}(\"{this_R}\", C_{rapitiy_bin})')
                    ## So, r_bbar/Rfractor_bbar = C(1+A_b)
                    ## So, r_b/Rfractor_b = C(1-A_b)
                    Rfactorbbar_Name='Rfac_bbar'+ch+era+rapitiy_bin
                    Rfactorb_Name   ='Rfac_b'   +ch+era+rapitiy_bin
                    
                    ##r_bbar = C*(1+1/R)/2 * (1+A_b)
                    ##--->Rfactor = [1+1/R]/2
                    this_Rfactorbbar ='(1+1/@0)/2'  ##@0 = R
                    
                    
                    ##r_b   = C*(1+R)/2 * (1-A_b)
                    ##--->Rfactor = [1+R]/2
                    this_Rfactorb ='(1+@0)/2'  ##@0 = R
                    
                    
                    self.modelBuilder.factory_( f'expr::{Rfactorbbar_Name}(\"{this_Rfactorbbar}\", {Rname})')
                    self.modelBuilder.factory_( f'expr::{Rfactorb_Name}(\"{this_Rfactorb}\", {Rname})')
                    
                    ##---
                    r_bbar_name = "r_bbar"+ch+era+rapitiy_bin
                    r_b_name    = "r_b"   +ch+era+rapitiy_bin
                    
                    this_r_bbar = "@0*@1*(1.+@2)" ## @0 = C / @1 = Rfactorbbar_Name / @2=A_b
                    this_r_b     = "@0*@1*(1.-@2)" ## @0 = C / @1 = Rfactorb_Name    / @2=A_b
                    self.modelBuilder.factory_( f'expr::{r_bbar_name}(\"{this_r_bbar}\", C_{rapitiy_bin},{Rfactorbbar_Name},A_b_{rapitiy_bin})')
                    self.modelBuilder.factory_( f'expr::{r_b_name}(\"{this_r_b}\", C_{rapitiy_bin},{Rfactorb_Name},A_b_{rapitiy_bin})')






        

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
        this_rapiditybin=''

        
        if 'ee' in bin: this_ch='ee'
        if 'mm' in bin: this_ch='mm'

        
        if '2016preVFP' in bin : this_era='2016preVFP'
        if '2016postVFP' in bin : this_era='2016postVFP'
        if '2017' in bin : this_era='2017'
        if '2018' in bin : this_era='2018'


        if 'high_peak' in bin : this_rapiditybin='high_peak'
        if 'mid_peak' in bin : this_rapiditybin='mid_peak'
        if 'low_peak' in bin : this_rapiditybin='low_peak'
        if 'broad' in bin : this_rapiditybin='broad'
        
        scale=1
        if 'DYbminus' in process:
            
            #r_b_name    = "r_b"   +ch+era

            r_b_name= "r_b" + this_ch+this_era+this_rapiditybin
            print("DY b-")
            scale=r_b_name
            
        elif 'DYbplus' in process:
            #r_bbar_name = "r_bbar"+ch+era

            print("DY b+")
            r_bbar_name= "r_bbar" + this_ch+this_era+this_rapiditybin
            scale=r_bbar_name

        print(process,scale)
        return scale
bbbarAsymFit=bbbarAsym()
